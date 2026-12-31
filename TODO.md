# TODO

## 当前实验 `2026-12-30-mjlab-g1-64env`

- [ ] 确认训练是否已停止或中断；若是，记录停止时间、最后 iteration、原因。
- [ ] 用 `model_6100.pt` 再做一次 `play.py --viewer viser` 评估：
  - Twist Enable，`lin_vel_x=0.5`，Track camera off
  - 打开 Contact points、Contact forces
  - 保存 Controls / Visualization / Rewards 截图
  - 记录是否仍双脚持续接触、是否出现交替接触/位移
- [ ] 训练结束后重新导出 TensorBoard CSV（最终 Step），覆盖或标 `final`。
- [ ] 补 `model_6100.pt` 的路径/大小/sha256 到 `artifacts.md`。
- [ ] 清理中间 checkpoint：至少保留 `model_4200.pt`、`model_6100.pt`、`policy.onnx`、`events.out.tfevents.*`、`params/`；其余 `model_*.pt` 可删。
- [ ] 检查 `policy.onnx` 输入/输出形状、归一化层是否包含在 ONNX 内、观测顺序、动作缩放、默认关节角。
- [ ] 决定是否做 MuJoCo Sim2Sim；若做，记录观测构造 98 维与关节顺序对齐。
- [ ] 若重新训练：先改奖励/指令配置或并行数，并在 `DECISIONS.md` / `REWARD_LOG.md` 记录改动，不要原样重跑。