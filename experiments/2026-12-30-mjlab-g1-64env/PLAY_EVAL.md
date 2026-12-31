# PLAY_EVAL

## 评估 1：`model_4200.pt`（中途评估）

- 命令：

```bash
python scripts/play.py Unitree-G1-Flat \
  --checkpoint-file=logs/rsl_rl/g1_velocity/2026-12-30_12-22-26/model_4200.pt \
  --viewer viser
```

- 环境：1 env，物理步长 0.005s，环境步长 0.02s，`http://localhost:8080`
- 模型结构：Actor 输入 98 维、输出 29 维 `joint_pos`，MLP 98→512→256→128→29 + ELU + `EmpiricalNormalization`；Critic 113 维。
- Viser 设置：
  - Controls → Commands → Twist：Enable 勾选
  - `lin_vel_x = 0.5`，`lin_vel_y = 0`，`ang_vel_z = 0`
  - Track camera：取消
  - Visualization：Contact points、Contact forces 打开
- 观察：
  - Contact points / Contact forces：双脚均有接触点和向上红色力箭头，持续双支撑；未观察到单脚离地摆动相。
  - 相对地面网格：无明显位移。
  - Rewards 面板（单环境瞬时）：`track_linear_velocity 0.3450`、`track_angular_velocity 0.9494`、`pose 0.8249`、`foot_gait 0.2708`、`stand_still 0.0000`、`is_terminated 0.0000`。
  - Metrics 面板：只有 `mean_action_acc`；输入 `error_vel_xy` 无匹配结果（因为 MetricsManager 只注册了 `mean_action_acc`）。
  - 渲染：`Actual RT 0.14x–0.17x (7–9 FPS)`。
- 结论（仅针对该次 checkpoint/评估）：
  - 未观察到行走/迈步；表现为静态双支撑站立。
  - `track_linear_velocity=0.3450` 不能单独作为会走证据。
- 证据：
  - Viser Controls 截图
  - Viser Visualization（Contact points/forces）截图
  - Viser Rewards 截图

## 评估 2：`model_6100.pt`（待补）

- 状态：训练目录已出现 `model_6100.pt` 与 `policy.onnx`（30 Dec 19:41），但尚未做 Viser 最终评估。
- 待办：按同样设置运行并补截图与结论。