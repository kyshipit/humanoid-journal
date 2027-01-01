# 2027-01-01-g1-pretrained-sim2sim

预训练策略 `kramp/unitree-g1-29dof-velocity-mjlab` 的 sim2sim 验证。

## 两条路线

1. `gaitkeeper` + `g1_view.py` + MuJoCo
   - 不经过 DDS / FSM。
   - 已验证：G1 站立并前进约 20 s，距离约 8.58 m，末段 vx 约 0.444 m/s。

2. `simulate_python` + `g1_ctrl`
   - DDS 已通，`g1_ctrl` 进入 `FSM: Start Passive`。
   - 按键未进入 `LowState.wireless_remote`，`FixStand` 未触发。

## 文件

- `SIM2SIM_REPORT.md`：完整报告
- `configs/changes.md`：配置改动、隔离安装与还原方式
- `scripts/`：虚拟手柄、时间线、探针、低状态监听脚本
- `logs/probe_output.txt`：虚拟手柄探针输出
- `artifacts.md`：模型、场景、视频路径与大小；大文件不入 Git