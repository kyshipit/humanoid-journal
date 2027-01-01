# humanoid-journal

人形机器人 RL / 仿真 / 部署实验档案仓。记录过程中的配置、命令、指标、截图、排障和结论。
## 当前实验

- [2026-12-30-mjlab-g1-64env](experiments/2026-12-30-mjlab-g1-64env/README.md)
  - 任务：`Unitree-G1-Flat`
  - 环境：WSL2 Ubuntu 22.04 + RTX 3060 Laptop 6GB + conda env `unitree_rl_mjlab` (Python 3.11)
  - 训练命令：`python scripts/train.py Unitree-G1-Flat --env.scene.num-envs=64`
  - 产物：`model_0.pt` ~ `model_6100.pt`、`policy.onnx`、TensorBoard events、`params/`
  - 状态：训练目录已到 `model_6100.pt`；已对 `model_4200.pt` 做 Viser 评估，观察为双脚持续接触、无明显位移；训练日志 iter 4613/4920 的 `error_vel_xy` 仍约 0.50/0.38、`fell_over` 为 1.0/1.33。
  - 结论边界：训练→checkpoint→`policy.onnx`→`play.py/Viser` 链路已验证；在官方奖励配置 + `num_envs=64` 下，已评估的 `model_4200.pt` 表现为站立/撑时间局部最优，未观察到行走。不能据此断言 `model_6100.pt` 或所有配置都学不会走。

- [2027-01-01-g1-pretrained-sim2sim](experiments/2027-01-01-g1-pretrained-sim2sim/README.md)
  - 预训练策略：`kramp/unitree-g1-29dof-velocity-mjlab`
  - 路线一：`gaitkeeper` + MuJoCo，已验证约 20 s / 8.58 m 行走。
  - 路线二：`simulate_python` + `g1_ctrl`，DDS 已通，FSM 停在 `Passive`，按键未进入 `LowState.wireless_remote`。


## 目录约定

- `SETUP.md`：环境安装、依赖修复、已知警告。
- `TODO.md`：待补数据与后续动作。
- `experiments/<日期-任务-num_envs>/`：每次实验独立目录，含 `PROGRESS.md`、`REWARD_LOG.md`、`DECISIONS.md`、`ROBUSTNESS_REPORT.md`、`PLAY_EVAL.md`、`metrics.csv`、`configs/`、`tensorboard_csv/`、`screenshots/`、`artifacts.md`。

## 大文件策略

`model_*.pt`、`policy.onnx`、`events.out.tfevents.*` 不直接提交到 Git；在 `artifacts.md` 记录路径、大小、sha256。