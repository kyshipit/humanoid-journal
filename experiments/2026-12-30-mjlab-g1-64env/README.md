# 2026-12-30-mjlab-g1-64env

## 目标

在 WSL2 + RTX 3060 6GB 上，用 `unitree_rl_mjlab` 的 `Unitree-G1-Flat` 任务跑通：

1. 训练启动与 checkpoint 保存；
2. `play.py --viewer viser` 加载 checkpoint 并交互评估；
3. 记录实际指标、截图、排障和结论边界。

## 环境

- WSL2 Ubuntu 22.04，RTX 3060 Laptop 6GB，驱动 546.30 / CUDA 12.3
- conda env `unitree_rl_mjlab`，Python 3.11
- `mjlab==1.6.0`，`mujoco==3.11.0`，`mujoco-warp==3.11.0`，`warp-lang==1.19.0+cu12`，`rsl-rl-lib==5.4.2`，`torch==2.9.1`

## 训练命令

```bash
cd ~/unitree_rl_mjlab
python scripts/train.py Unitree-G1-Flat --env.scene.num-envs=64
```

物理步长 0.005 s，环境步长 0.02 s。

## 产物

训练目录：

```text
unitree_rl_mjlab/logs/rsl_rl/g1_velocity/2026-12-30_12-22-26/
```

- `model_0.pt` ~ `model_6100.pt`（每个约 5.3M）
- `policy.onnx`（879k，sha256 见 `artifacts.md`）
- `events.out.tfevents.1798604922.verba.2026.0`（约 14M）
- `params/`

## 关键观测（只写证据）

- 目录清单最新到 `model_6100.pt`、`policy.onnx`，修改时间 30 Dec 19:41；TensorBoard 事件文件到 19:46。
- 训练日志：
  - iter 833：episode length 26.60，error_vel_xy 0.0394，steps/s 648
  - iter 4613：episode length 424.82，error_vel_xy 0.4989，fell_over 1.0000，time_out 0，steps/s 341
  - iter 4920：episode length 431.47，error_vel_xy 0.3841，fell_over 1.3333，time_out 0，steps/s 348
- `model_4200.pt` 的 Viser 评估：在 Twist Enable、`lin_vel_x=0.5`、Track camera off 下，Contact points/forces 显示双脚持续接触，无交替摆动相，相对网格无明显位移。详见 `PLAY_EVAL.md`。

## 结论边界

- 已验证：训练→checkpoint→`policy.onnx`→`play.py/Viser` 加载链路跑通。
- 已验证：`model_4200.pt` 在该次 Viser 评估中未观察到行走；表现为静态双支撑。
- 未验证：`model_6100.pt` 最终行为；未做 ONNX 输入输出/归一化检查；未做 MuJoCo Sim2Sim；未做真机部署。
- 不把 `track_linear_velocity` 单值当作“会走”的证据。

## 证据索引

- `PROGRESS.md`
- `metrics.csv`
- `REWARD_LOG.md`
- `DECISIONS.md`
- `ROBUSTNESS_REPORT.md`
- `PLAY_EVAL.md`
- `artifacts.md`
- `configs/`
- `tensorboard_csv/`
- `screenshots/`

