# DECISIONS

- **D-001 选 `unitree_rl_mjlab` 作为本次 RL 入口**
  - 理由：WSL2 + RTX 3060 6GB 下基于 MuJoCo Warp，避免 Isaac Sim/Omniverse 依赖；仓库带 `Train → Play → Sim2Real` 流程和自动导出 `policy.onnx`。
  - 证据：`SETUP.md`、训练目录 `policy.onnx`。

- **D-002 修复 Warp 用 `+cu12` wheel，不升级 Windows 驱动**
  - 理由：默认 `warp-lang 1.19.0` 为 CUDA 13 构建，驱动 12.3 报 `Invalid device identifier: cuda:0`；CUDA 12 构建要求驱动 ≥525，当前 546.30 满足。
  - 证据：修复后日志显示 `CUDA Toolkit 12.9, Driver 12.3` 且识别 `cuda:0 RTX 3060`。
  - 代价：`CUDA Graphs disabled: driver 12.3 < 12.4`，性能降级。

- **D-003 `num_envs=64` 起步**
  - 理由：6GB 显存下先验证闭环与显存边界。
  - 证据：iter 833 记录 648 steps/s；后续 4613/4920 为 341/348 steps/s。具体显存读数未保存，待补。

- **D-004 训练与 `play.py/Viser` 不要长期同时开**
  - 理由：Steps/s 从 648 降到 341 与 episode 变长同时发生；是否由 play/Viser 抢占资源导致未验证。
  - 证据：iter 4613 日志 `Steps per second: 341`，`Collection time: 4.278s`。标记待验证。

- **D-005 不把 `track_linear_velocity=0.345` 当作“会走”**
  - 理由：Viser Visualization 显示 `model_4200.pt` 双脚持续接触、无交替摆动相、相对网格无明显位移；训练 `error_vel_xy≈0.38–0.50`。
  - 证据：`PLAY_EVAL.md`、Viser Rewards/Visualization 截图。

- **D-006 暂不原样跑满 10001 轮**
  - 理由：4613/4920 的 `fell_over` 为 1.0/1.3333、`time_out=0`、`error_vel_xy` 仍 0.38–0.50；已有证据显示当前配置易停在站立/撑时间策略。继续原样跑收益低。
  - 若继续：先关 play/Viser，设早停点，补最新 checkpoint 评估后再决定。

- **D-007 记录与结论分开**
  - 理由：TensorBoard 实际分组与之前假设不同（如 `Train` 确有 `mean_episode_length` CSV，但 Viser MetricsManager 只有 `mean_action_acc`）。
  - 规则：只写日志/CSV/截图能证明的内容，其余写“待验证”。