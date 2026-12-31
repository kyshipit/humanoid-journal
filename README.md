# humanoid-journal

人形机器人 RL / 仿真 / 部署实验档案仓。记录过程中的配置、命令、指标、截图、排障和结论。
## 当前实验

- [2026-12-30-mjlab-g1-64env](experiments/2026-12-30-mjlab-g1-64env/README.md)
  - 任务：`Unitree-G1-Flat`
  - 环境：WSL2 Ubuntu 22.04 + RTX 3060 Laptop 6GB + conda env `unitree_rl_mjlab` (Python 3.11)
  - 训练命令：`python scripts/train.py Unitree-G1-Flat --env.scene.num-envs=64`
  - 产物：`model_0.pt` ~ `model_6100.pt`、`policy.onnx`、TensorBoard events、`params/`
  - 状态：训练目录已到 `model_6100.pt`；`model_4200.pt` 已做 Viser 评估，观察为双脚持续接触、无可见位移；`model_6100.pt` 最终 Viser 评估待补。

## 目录约定

- `SETUP.md`：环境安装、依赖修复、已知警告。
- `TODO.md`：待补数据与后续动作。
- `experiments/<日期-任务-num_envs>/`：每次实验独立目录，含 `PROGRESS.md`、`REWARD_LOG.md`、`DECISIONS.md`、`ROBUSTNESS_REPORT.md`、`PLAY_EVAL.md`、`metrics.csv`、`configs/`、`tensorboard_csv/`、`screenshots/`、`artifacts.md`。

## 大文件策略

`model_*.pt`、`policy.onnx`、`events.out.tfevents.*` 不直接提交到 Git；在 `artifacts.md` 记录路径、大小、sha256。