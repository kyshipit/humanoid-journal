# REWARD_LOG

## 来源

- play 日志：`scripts/play.py ... --checkpoint-file=model_4200.pt`
- 终端训练日志：833 / 4613 / 4920

## 16 项奖励权重（play 日志原样）

| 名称 | 权重 |
|---|---:|
| track_linear_velocity | 1.0 |
| track_angular_velocity | 1.0 |
| body_orientation_l2 | -1.0 |
| pose | 1.0 |
| body_ang_vel | -0.05 |
| angular_momentum | -0.025 |
| is_terminated | -200.0 |
| joint_acc_l2 | -2.5e-07 |
| joint_pos_limits | -10.0 |
| action_rate_l2 | -0.05 |
| foot_gait | 0.5 |
| foot_clearance | -1.0 |
| foot_slip | -0.25 |
| soft_landing | -0.001 |
| stand_still | -1.0 |
| self_collisions | -1.0 |

## 观测到的分项（有证据）

### 训练终端（episode 平均）
- iter 833：`track_linear_velocity 0.0075`、`track_angular_velocity 0.0022`、`pose 0.0053`、`foot_gait 0.0073`、`action_rate_l2 -0.0326`、`is_terminated -0.2000`、`stand_still -0.0031`
- iter 4613：`track_linear_velocity 0.1094`、`track_angular_velocity 0.0732`、`pose 0.1542`、`foot_gait 0.0917`、`action_rate_l2 -0.4268`、`is_terminated -0.2000`、`stand_still 0.0000`
- iter 4920：`track_linear_velocity 0.1388`、`track_angular_velocity 0.0680`、`pose 0.1196`、`foot_gait 0.0678`、`action_rate_l2 -0.4049`、`is_terminated -0.2000`、`stand_still -0.0211`

### Viser Rewards（model_4200，单环境瞬时）
- `track_linear_velocity 0.3450`
- `track_angular_velocity 0.9494`
- `body_orientation_l2 -0.0077`
- `pose 0.8249`
- `body_ang_vel -0.0220`
- `angular_momentum -0.0074`
- `is_terminated 0.0000`
- `joint_acc_l2 -0.0018`
- `joint_pos_limits 0.0000`
- `action_rate_l2 -0.0020`
- `foot_gait 0.2708`
- `foot_clearance -0.0010`
- `foot_slip -0.0000`
- `soft_landing 0.0000`
- `stand_still 0.0000`
- `self_collisions 0.0000`

## 观察与待验证

- 训练中 `track_linear_velocity` 从 0.0075 升到 0.1094/0.1388；同时 `error_vel_xy` 在 4613/4920 为 0.4989/0.3841（若指令约 0.5，接近未前进）。
- `model_4200` 的 Viser 瞬时 `track_linear_velocity=0.3450`、`pose=0.8249`，但 Visualization 显示双脚持续接触、无可见位移；不能把该瞬时值当作“会走”的证据。
- `stand_still` 在 4920 为 -0.0211（开始出现负值）；其在 Viser 瞬时为 0。
- 本次训练未修改奖励权重；若后续改权重，在此追加“日期/改动/证据/结果”。