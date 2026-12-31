# SETUP

## 硬件与系统

- GPU：NVIDIA GeForce RTX 3060 Laptop GPU，6 GiB
- 宿主：Windows 11 + WSL2 Ubuntu 22.04
- 驱动：546.30 / CUDA 12.3（`nvidia-smi` 报告）
- Python 环境管理：Miniforge3
- conda 环境：`unitree_rl_mjlab`，Python 3.11

## 关键依赖（来自安装输出与 play 日志）

- `mjlab==1.6.0`
- `mujoco==3.11.0`
- `mujoco-warp==3.11.0`
- `warp-lang==1.19.0+cu12`（修复后）
- `rsl-rl-lib==5.4.2`
- `torch==2.9.1`

## 环境修复记录

### 1. Warp CUDA 13 构建与驱动 12.3 不匹配

现象：`train.py` 启动报

```text
Warp 1.19.0 initialized:
   CUDA Toolkit 13.4, Driver 12.3 (insufficient CUDA driver version!)
...
ValueError: Invalid device identifier: cuda:0
```

原因：`pip install -e .` 默认装到 CUDA 13 构建的 `warp-lang 1.19.0`，要求驱动 ≥ 13.0；当前驱动 12.3。

修复：强制安装 CUDA 12 构建：

```bash
conda activate unitree_rl_mjlab
pip install --force-reinstall --no-deps \
  https://github.com/NVIDIA/warp/releases/download/v1.19.0/warp_lang-1.19.0+cu12-py3-none-manylinux_2_28_x86_64.whl
```

验证：

```bash
python -c "import warp as wp; wp.init(); print(wp.get_device('cuda:0'))"
```

修复后训练/play 日志显示：

```text
Warp 1.19.0 initialized:
   CUDA Toolkit 12.9, Driver 12.3
   Devices:
     "cpu"      : "x86_64"
     "cuda:0"   : "NVIDIA GeForce RTX 3060 Laptop GPU" (6 GiB, sm_86, mempool enabled)
```

### 2. 已知警告（不阻断）

- `CUDA version < 12.4 detected` / `CUDA Graphs disabled: driver 12.3 < 12.4`
  - 现象：训练和 play 都出现。
  - 结论：驱动 12.3 导致的性能降级，CUDA Graphs 被禁用；训练仍可推进。
- `MULTICCD is enabled, but ... CYLINDER/CYLINDER/BOX/MESH ... At most 1 contact will be generated`
  - 结论：mjwarp 已知接触限制；当前记录未验证其对平地行走的量化影响。
- WSL2 图形：此前 `glxinfo -B` 输出 `OpenGL renderer string: D3D12 (NVIDIA GeForce RTX 3060 Laptop GPU)`；MuJoCo viewer 可打开；`libEGL_nvidia.so` 不存在属 WSL2 正常现象，未安装 Linux 显示驱动。

## 训练与评估命令

```bash
conda activate unitree_rl_mjlab
cd ~/unitree_rl_mjlab
python scripts/train.py Unitree-G1-Flat --env.scene.num-envs=64
```

```bash
python scripts/play.py Unitree-G1-Flat \
  --checkpoint-file=logs/rsl_rl/g1_velocity/2026-12-30_12-22-26/model_4200.pt \
  --viewer viser
```

Viser 默认监听 `http://localhost:8080`。
