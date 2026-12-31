# Reward weights

来自 play 日志：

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