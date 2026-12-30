人形机器人 RL 实验与排障档案

- 实验索引：`experiments/2026-12-30-mjlab-g1-64env`。
- 硬件与环境摘要：RTX 3060 6GB、Win11、WSL2 Ubuntu22.04、驱动 546.30/CUDA12.3、conda env `unitree_rl_mjlab`。
- 当前结论边界：已跑通训练→checkpoint→`policy.onnx`→play/Viser；中途 checkpoint 观察为站立/无双脚交替；不写“会走”。
- 大文件策略：不提交 `model_*.pt`、`policy.onnx`、events 大文件，只在 `artifacts.md` 记录路径/大小/sha256。