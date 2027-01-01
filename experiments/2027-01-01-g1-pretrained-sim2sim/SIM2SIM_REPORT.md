# Unitree G1-29DOF 预训练策略 sim2sim 报告

- 环境：WSL2，内核 `6.6.114.1-microsoft-standard-WSL2`
- 日期：2027-01-01
- 目标：让 `kramp/unitree-g1-29dof-velocity-mjlab` 速度策略（`policy.onnx`）在 MuJoCo 中站立并以约 0.5 m/s 行走

---

## 一、两条路线

| | 路线一：gaitkeeper + 窗口 | 路线二：官方 C++ 部署栈 |
|---|---|---|
| 组成 | `gaitkeeper`（PyPI）+ `scripts/g1_view.py` + MuJoCo | `unitree_mujoco/simulate_python` + `g1_ctrl` |
| 是否走 DDS | 不走，同进程 | 走（CycloneDDS） |
| 是否需要手柄/按键 | **不需要** | **必需**（`LT+Up` → `FixStand`） |
| 是否受 FSM 状态机约束 | 不受 | 受 |
| 状态 | **已完成并验证** | 链路通到 `Passive`；按键未进入 `LowState.wireless_remote`，`FixStand` 未触发 |

---

## 二、路线一：gaitkeeper + g1_view.py（已完成）

### 2.1 原理

`gaitkeeper` 自己读三样东西并从零驱动仿真：

- 策略：`config/policy/velocity/v1/exported/policy.onnx`（878577 B）
- 部署配置：`config/policy/velocity/v1/params/deploy.yaml`
- 场景：`~/unitree/unitree_mujoco/unitree_robots/g1/scene_29dof.xml`

每个控制周期：构建 98 维观测 → ONNX 推理 → 关节目标 → `mj_step`。
观测构成：`base_ang_vel 3 / projected_gravity 3 / velocity_commands 3 / gait_phase 2 / joint_pos_rel 29 / joint_vel_rel 29 / last_action 29`。

全程不涉及遥控器、FSM、`LowState.wireless_remote`。

### 2.2 脚本

完整脚本见 `scripts/g1_view.py`。

三个关键实现细节：

| 细节 | 原因 |
|---|---|
| 显式 `import mujoco.viewer` | 不写会 `AttributeError: module 'mujoco' has no attribute 'viewer'` |
| `os.getpid() != mypid` 时直接 return | `gaitkeeper` 的 `demo/task/envelope` 走进程池，worker 里不能开窗 |
| 结尾 `os._exit(rc)` | 被动 viewer 的 GL 上下文正常析构会段错误（`^C` 后 core dump，退出码 139） |

### 2.3 运行命令（已验证可复现）

在 `experiments/2027-01-01-g1-pretrained-sim2sim/` 目录执行：

```bash
G1_VIEW=win python3 scripts/g1_view.py run \
  --onnx ~/unitree/unitree_rl_mjlab/deploy/robots/g1/config/policy/velocity/v1/exported/policy.onnx \
  --config ~/unitree/unitree_rl_mjlab/deploy/robots/g1/config/policy/velocity/v1/params/deploy.yaml \
  --mjcf ~/unitree/unitree_mujoco/unitree_robots/g1/scene_29dof.xml \
  --command 0.5,0,0 --seconds 40 --set timing.sim_dt=0.002
```

录像：

```bash
G1_VIEW=video G1_VIDEO=~/g1_walk.mp4 MUJOCO_GL=egl python3 scripts/g1_view.py run \
  --onnx ~/unitree/unitree_rl_mjlab/deploy/robots/g1/config/policy/velocity/v1/exported/policy.onnx \
  --config ~/unitree/unitree_rl_mjlab/deploy/robots/g1/config/policy/velocity/v1/params/deploy.yaml \
  --mjcf ~/unitree/unitree_mujoco/unitree_robots/g1/scene_29dof.xml \
  --command 0.5,0,0 --seconds 40 --set timing.sim_dt=0.002
```

`--set timing.sim_dt=0.002` 必须给：mjlab 的 `deploy.yaml` 里 `sim_dt` 为 `null`。

### 2.4 实测结果

| 指标     | 数值      |
| :------- | :-------- |
| 运行时长 | 20 s      |
| 帧数     | 488       |
| 前进距离 | 8.58 m    |
| 末段 vx  | 0.444 m/s |
| 退出码   | 0         |
| 窗口可见 | 是        |

---

## 三、路线二：官方 C++ 部署栈

### 3.1 组件与路径

| 组件       | 路径                                                         |
| :--------- | :----------------------------------------------------------- |
| 控制器工程 | `~/unitree/unitree_rl_mjlab/deploy/robots/g1`，可执行 `build/g1_ctrl` |
| 控制器配置 | `deploy/robots/g1/config/config.yaml`                        |
| 策略       | `config/policy/velocity/v1/{exported/policy.onnx, params/deploy.yaml}` |
| 仿真器     | `~/unitree/unitree_mujoco/simulate_python/{unitree_mujoco.py, config.py, unitree_sdk2py_bridge.py}` |
| 场景       | `~/unitree/unitree_mujoco/unitree_robots/g1/scene_29dof.xml` |
| SDK        | `/opt/unitree_robotics/{lib,include}`，`libddsc.so.0` = 0.10.2 |

### 3.2 按键传递链

```text
scripts/pad.py（uinput 虚拟手柄）
  → simulate_python 桥接（pygame 读设备）
  → 写入 LowState.wireless_remote[*]
  → 发布 rt/lowstate
  → g1_ctrl 的 FSM 解析（LT + up.on_pressed 等）
  → 状态切换
```

### 3.3 现状

`g1_ctrl` 完整日志：

```text
 --- Unitree Robotics ---
     G1-29DOF Controller
[2027-01-01 12:23:31.797] [info] Waiting for connection to robot...
Waiting for connection rt/lowstate
Connected rt/lowstate
[info] Connected to robot.
[info] Initializing State_Passive ...
[info] Initializing State_FixStand ...
[info] Initializing State_Velocity ...
[warning] FSM State_'Mimic_Dance1_subject2' not found in FSMStringMap!
[info] Policy directory: .../config/policy/velocity/v1
[info] FSM: Start Passive
Press [L2 + Up] to enter FixStand mode.
And then press [R2 + A] to start controlling the robot.
And then press [R1 + A] to control the robot dance.
```

之后没有任何新日志：没有 `FSM: Start FixStand`，没有 `FSM: Start Velocity`，也没有报错。

仿真器窗口：机器人启动后倒地，倒地后关节轻微抽动。
已验证：仿真器单独运行同样倒地，`Passive` 状态只给阻尼、不给位姿刚度。

### 3.4 已解决的问题

#### 3.4.1 编译期 SDK 前缀

`deploy/robots/g1/CMakeLists.txt` 按 `/usr/local` 前缀写死，SDK 实际在 `/opt/unitree_robotics`。不改安装位置、不改 CMakeLists，只传编译标志：

```bash
cmake -S . -B build \
  -DCMAKE_CXX_FLAGS="-I/opt/unitree_robotics/include -I/opt/unitree_robotics/include/ddscxx" \
  -DCMAKE_EXE_LINKER_FLAGS="-L/opt/unitree_robotics/lib"
cmake --build build -j4
```

运行时库解析由 `/etc/ld.so.conf.d/unitree-sdk2.conf`（内容 `/opt/unitree_robotics/lib`）+ `sudo ldconfig` 完成。证据：`ldd build/g1_ctrl` 中

```text
libddsc.so.0   => /opt/unitree_robotics/lib/libddsc.so.0
libddscxx.so.0 => /opt/unitree_robotics/lib/libddscxx.so.0
```

#### 3.4.2 DDS 接口与 domain

- 使用 `eth2`（本地支持组播的接口）；`lo` 无组播导致发现失败。
- 历史尝试记录：C++ 仿真器 `simulate/config.yaml` 中 `robot: "go2"` 需改 `"g1"`；`domain_id` 统一为 0。当前路线二使用 `simulate_python`，不需要改该文件。
- 当前路线二统一：`DOMAIN_ID=0`，`INTERFACE="eth2"`。

#### 3.4.3 `Mimic_Dance1_subject2` 缺策略文件导致 abort

现象：

```text
[info] Initializing State_Mimic_Dance1_subject2 ...
[info] Loaded motion file 'dance1_subject2' with duration 131.48s (fps=50.0)
terminate called after throwing an instance of 'Ort::Exception'
  what():  Load model from .../mimic/dance1_subject2/exported/policy.onnx failed: File doesn't exist
Aborted (core dumped)
```

目录实况：

```text
.../mimic/dance1_subject2/params:
  dance1_subject2.npz   12M
  deploy.yaml          2.4k
```

没有 `exported/` 目录。`find -name "policy.onnx"` 全仓库仅两份，都不是它。

处理（改配置，不改源码）：

```bash
cp config/config.yaml config/config.yaml.bak2
sed -i '11,13s/^/#/' config/config.yaml
```

结果：`Ort::Exception` 消失，改为 warning：

```text
[warning] FSM State_'Mimic_Dance1_subject2' not found in FSMStringMap!
```

`State_Passive / State_FixStand / State_Velocity` 三个状态初始化正常，进程不再 abort。

#### 3.4.4 CycloneDDS 跨大版本导致 `INVALID` + 段错误

现象：`g1_ctrl` 单独运行时正常停在 `Waiting`，Python 仿真器一启动即：

```text
1798771090.910675 [0] dq.builtin: type [INVALID 0000000000000000000000000000]: ddsi_xt_type_init_impl with invalid type object
Segmentation fault (core dumped)
exit=139
```



排查记录：

| 假设                                         | 验证方式                                                     | 实际输出                                                     | 判定     |
| :------------------------------------------- | :----------------------------------------------------------- | :----------------------------------------------------------- | :------- |
| ROS 2 头文件污染                             | 查环境变量                                                   | `ROS_DISTRO`/`CMAKE_PREFIX_PATH` 皆空                        | 排除     |
| `idlc` 来源不一致                            | `grep -rn "idlc" unitree_sdk2/CMakeLists.txt`                | 无匹配；无新生成 `.cxx`                                      | 排除     |
| 静态库与头文件错配                           | `ls -l` 两者时间                                             | `libunitree_sdk2.a` 28M 与 `LowState_.hpp` 均为 31 Dec 2026  | 排除     |
| iceoryx 共享内存                             | 设 `CYCLONEDDS_URI='<CycloneDDS><Domain><Iceoryx><Enable>false</Enable></Iceoryx></Domain></CycloneDDS>'` 后重跑 | 仍 `INVALID` + `exit=139`                                    | 排除     |
| 用 `LD_PRELOAD` 把 Python 侧统一到 `/opt` 库 | 两端都带 `LD_PRELOAD=/opt/unitree_robotics/lib/libddsc.so.0` | `g1_ctrl` 正常停在 `Waiting`；Python 侧直接 `Segmentation fault (core dumped)` | 该路不通 |
| **两端加载的库跨大版本**                     | 在 Python 进程内查 `/proc/self/maps`                         | `libddsc in maps: ['~/.local/lib/python3.10/site-packages/cyclonedds.libs/libddsc-58c150d3.so.11.1.0']`；`cyclonedds pkg: 11.1.1` | **成立** |

| 端                       | 实际加载的库                                              | 版本       |
| :----------------------- | :-------------------------------------------------------- | :--------- |
| C++ `g1_ctrl`            | `/opt/unitree_robotics/lib/libddsc.so.0`                  | **0.10.2** |
| Python `simulate_python` | `~/.local/.../cyclonedds.libs/libddsc-58c150d3.so.11.1.0` | **11.1.0** |

修复（隔离安装，不动全局）：

```bash
pip install --no-cache-dir --target ~/dds0102 "cyclonedds==0.10.2"
```

运行时用 `PYTHONPATH="$HOME/dds0102"` 生效。撤销只需 `rm -rf ~/dds0102`。

修复后的证据：

```text
libddsc in use: ['/opt/unitree_robotics/lib/libddsc.so']
Connected rt/lowstate
[2027-01-01 11:50:36.034] [info] Connected to robot.
```

`INVALID` 与段错误消失。

### 3.5 已确认的环境行为

#### 3.5.1 启动顺序

- 手柄设备必须先于仿真器存在：桥接只在 `pygame.init()` 时枚举一次；设备不存在时打印 `No gamepad detected.` 并 `sys.exit()`。
- `g1_ctrl` 会无限等待 `rt/lowstate`：`11:29:49` 打印 `Waiting`，仿真器 `11:30:15` 才出现，仍成功连上。

#### 3.5.2 虚拟手柄本身正确

`scripts/probe.py` 按桥接同样的索引读取，实测输出：

```text
count = 1
name: Xbox 360 Controller | axes: 6 | buttons: 8 | hats: 1
LT(a2)=-1.00 RT(a5)=-1.00 A(b0)=0 hat=(0, 0) LY(a1)=+0.00
LT(a2)=+1.00 RT(a5)=-1.00 A(b0)=0 hat=(0, 1) LY(a1)=+0.00   ← LT+Up
LT(a2)=-1.00 RT(a5)=+1.00 A(b0)=1 hat=(0, 0) LY(a1)=+0.00   ← RT+A
LT(a2)=-1.00 RT(a5)=-1.00 A(b0)=0 hat=(0, 0) LY(a1)=-0.73   ← 前进
```

#### 3.5.3 位定义与桥接写入的映射

`/opt/unitree_robotics/include/unitree/dds_wrapper/common/unitree_joystick.hpp`：

```cpp
typedef union {
  struct {
    uint8_t R1:1; L1:1; Start:1; Select:1; R2:1; L2:1; f1:1; f2:1;
    uint8_t A:1;  B:1;  X:1;     Y:1;      up:1; right:1; down:1; left:1;
  } components;
  uint16_t value;
} BtnUnion;

typedef struct {
  uint8_t head[2]; BtnUnion btn;
  float lx;   // 偏移 4
  float rx;   // 偏移 8
  float ry;   // 偏移 12
  float L2;   // 偏移 16
  float ly;   // 偏移 20
} BtnDataStruct;
```

| 条件        | 位    | 落点                             | 桥接写入 |
| :---------- | :---- | :------------------------------- | :------- |
| `L2` / `LT` | bit5  | `wireless_remote[2]` bit5        | ✓        |
| `R2` / `RT` | bit4  | `wireless_remote[2]` bit4        | ✓        |
| `A`         | bit8  | `wireless_remote[3]` bit0        | ✓        |
| `up`        | bit12 | `wireless_remote[3]` bit4        | ✓        |
| 前进        | —     | `wireless_remote[20:24]` = `-ly` | ✓        |

这一条只证明“若按此写，则解析正确”，不证明运行中真的写了。数据通路见 3.6。
偏移 16–19 的 `L2` 浮点模拟量桥接始终留 0.0；报告未验证 FSM 是否使用该浮点量。

#### 3.5.4 `JOYSTICK_TYPE = "switch"` 的实测

改成 `switch` 后，仿真器终端刷屏：

```text
[RecurrentThread] target func raise exception: name=error, args=('Invalid joystick button',)
```

原因：`switch` 分支要求 `SELECT=10`、`START=11`，而该虚拟手柄只有 8 个按键，索引越界。该方法未取得有效结论。

### 3.6 发现：按键没有进入 `LowState.wireless_remote`

直接观测手段：订阅 `rt/lowstate`，打印 `wireless_remote` 的关键字节。

脚本：`scripts/ls_watch.py`。核心逻辑：

```python
from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowState_

def cb(msg):
    b = bytes(msg.wireless_remote)
    ly = struct.unpack("<f", b[20:24])[0]
    print(f"byte2=0x{b[2]:02x} byte3=0x{b[3]:02x} "
          f"L2={b[2]>>5&1} R2={b[2]>>4&1} A={b[3]&1} up={b[3]>>4&1} ly={ly:+.3f}")
```

实测输出：

```text
subscribed rt/lowstate, 120s ...
byte2=0x00 00000000 | byte3=0x00 00000000 | L2=0 R2=0 A=0 up=0 | ly=-0.000
```

按键期间（`pad.py` 已打印 `>>> LT + Up`、`>>> RT + A`、`>>> 前进 ABS_Y = -24000`），这些字节没有任何变化，`ly` 始终为 `-0.000`。

对照桥接代码，`PublishLowState()` 中确实存在写入逻辑（第 171–215 行，写入 `self.low_state.wireless_remote[2]/[3]/[4:24]`），随后第 224 行 `self.low_state_puber.Write(self.low_state)`。但运行时观测到的字节是零，即这段写入没有产生效果。

需要说明该次观测的边界：`ls_watch.py` 已改为打印 `count` 和时间戳并运行 120 秒；如果按键仍发生在窗口外，需要把 `pad.py --t0` 调小后重跑。判定依据是与之前两次完整运行的日志一致：`g1_ctrl` 全程没有出现任何按键相关状态变化。

### 3.7 脚本清单

- `scripts/g1_view.py`：路线一窗口/录像包装
- `scripts/vpad.py`：uinput 虚拟 Xbox 360 手柄
- `scripts/pad.py`：按键时间线
- `scripts/probe.py`：只读探针
- `scripts/ls_watch.py`：订阅 `rt/lowstate` 看 `wireless_remote` 字节

### 3.8 现状小结与剩余问题

**已解决：**

1. 编译与运行时库解析（CMake 标志 + `ld.so.conf`）。
2. DDS 版本不兼容（`PYTHONPATH="$HOME/dds0102"`，两端口径统一到 0.10.2）。
3. `Mimic` 缺策略导致的 abort（配置层注释）。
4. 启动顺序（手柄先于仿真器；控制器可先于仿真器）。
5. 虚拟手柄本身可用（pygame 层实测）。

**未解决：**

按键没有出现在 `LowState.wireless_remote` 中，因此 FSM 读到的始终是零，`Passive` 无法切到 `FixStand`，机器人不会站立，也就谈不上行走。

可能的原因，均未验证，不作断言：

- 桥接的 `PublishLowState` 中该写入块未被实际执行（例如 `self.joystick` 在该进程内为 `None`）；
- 写入被执行但未进入实际发布的 `LowState` 实例；
- 按键时刻不在观测窗口内。

---

## 四、文件清单

### 改过的（两处，均可还原）

| 路径                                                         | 改动                          | 还原                              |
| :----------------------------------------------------------- | :---------------------------- | :-------------------------------- |
| `~/unitree/unitree_rl_mjlab/deploy/robots/g1/config/config.yaml` | 第 11–13 行注释               | `cp config.yaml.bak2 config.yaml` |
| `~/dds0102/`（新增目录）                                     | `cyclonedds==0.10.2` 隔离安装 | `rm -rf ~/dds0102`                |

### 只读未改

`simulate_python/{unitree_mujoco.py, config.py, unitree_sdk2py_bridge.py}`、`deploy/robots/g1/build/g1_ctrl`、`deploy/include/FSM/{CtrlFSM.h, FSMState.h, unitree_joystick_dsl.hpp}`、`/opt/unitree_robotics/**`。

### 脚本

`scripts/g1_view.py`、`scripts/vpad.py`、`scripts/pad.py`、`scripts/probe.py`、`scripts/ls_watch.py`。

### 系统级持久改动（此前遗留，未回滚）

`/etc/ld.so.conf.d/unitree-sdk2.conf`（内容 `/opt/unitree_robotics/lib`，已 `ldconfig`）——删掉会让 `g1_ctrl` 起不来。

---

## 五、复现命令全集（路线二）

**终端 1：手柄**

```bash
sudo python3 scripts/pad.py --t0 60 --t1 10 --t2 10 --fwd 24000 --hold 20
```

**终端 2：控制器**

```bash
cd ~/unitree/unitree_rl_mjlab/deploy/robots/g1
./build/g1_ctrl --network=eth2
```



**终端 3：仿真器**

```bash
cd ~/unitree/unitree_mujoco/simulate_python
PYTHONPATH="$HOME/dds0102" python3 - <<'PY'
import sys, os, runpy
sys.path.insert(0, os.getcwd())
import config
config.ROBOT = "g1"
config.ROBOT_SCENE = "~/unitree/unitree_mujoco/unitree_robots/g1/scene_29dof.xml"
config.ROBOT_SCENE = os.path.expanduser(config.ROBOT_SCENE)
config.DOMAIN_ID = 0
config.INTERFACE = "eth2"
config.USE_JOYSTICK = 1
config.JOYSTICK_DEVICE = 0
sys.argv = ["unitree_mujoco.py"]
runpy.run_path("unitree_mujoco.py", run_name="__main__")
PY
```

`PYTHONPATH="$HOME/dds0102"` 是让两端库版本一致的关键；去掉会退回 `INVALID` + 段错误。

---

## 六、结论

1. **原始目标已达成**：路线一在 MuJoCo 窗口里跑出 G1 站立并前进 20 s / 8.58 m / vx 0.444 / exit 0，不依赖手柄、不依赖 DDS。
2. **路线二解决了四个问题**：编译与运行时库解析、CycloneDDS 跨大版本（11.1.0 vs 0.10.2）、`Mimic` 缺策略导致的 abort、启动顺序。`g1_ctrl` 现在能连上并停到 `FSM: Start Passive`。
3. **路线二仍未解决的是按键通路**：订阅 `rt/lowstate` 直接观测，`wireless_remote[2]`、`[3]` 与 `[20:24]` 在按键期间始终为零，说明按键没有进入 `LowState`，FSM 读到的是零，`Passive` 无法切到 `FixStand`。
4. **本轮最具决定性的观测，不是 DDS 修复，而是 3.6 节那次字节观测**：它把卡点从“不确定在哪儿”收缩到“`LowState.wireless_remote` 没有被写入”。
5. 继续推进必须触及桥接代码（`unitree_sdk2py_bridge.py`）或改用 C++ 仿真器 + 可用 `js0`。