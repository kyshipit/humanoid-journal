# PROGRESS

| iteration | 时间/来源 | Total steps | Steps/s | Episode length | Mean reward | error_vel_xy | error_vel_yaw | fell_over | time_out | track_linear_velocity | track_angular_velocity | pose | foot_gait | mean_action_acc | 观察 | 证据 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 833 | 训练终端 | 1281024 | 648 | 26.60 | -4.70 | 0.0394 | 0.1351 | 高波动，日志显示 2.6818（注：该行终端字段与后续格式不同，按原样记录） | 0.0000 | 0.0075 | 0.0022 | 0.0053 | 0.0073 | 1.1890 | 早期；episode 短，动作抖动大，频繁终止 | 终端文本（见对话记录） |
| 4613 | 训练终端 | 7087104 | 341 | 424.82 | -9.16 | 0.4989 | 1.1375 | 1.0000 | 0.0000 | 0.1094 | 0.0732 | 0.1542 | 0.0917 | 1.2388 | episode 变长到约 8.5 s；最终 fell_over=1.0；线速度误差仍接近 0.5 | `screenshots/02_train_iter_4920.txt` 前后的终端记录 |
| 4920 | `02_train_iter_4920.txt` | 7558656 | 348 | 431.47 | -9.12 | 0.3841 | 1.0956 | 1.3333 | 0.0000 | 0.1388 | 0.0680 | 0.1196 | 0.0678 | 1.2397 | episode 长度继续约 431；fell_over 仍为 1.3333；线速度跟踪仍低 | `screenshots/02_train_iter_4920.txt` |

## 备注

- 833 行中 `fell_over` 数值来自早期 833 终端块 `Episode_Termination/fell_over: 2.6818`；后续日志字段已变化为 1.0/1.3333，按原样记录，不作跨版本比较。
- `Mean reward` 变负（-4.70 → -9.12）与 episode 变长同时发生，不能单独解读为退化；同时 `action_rate_l2` 累计惩罚变大约 -0.4。
- `error_vel_xy` 在 4613/4920 接近 0.38–0.50；若指令量级约 0.5，实际线速度接近 0，表示线速度跟踪未学会。
- 目录清单已到 `model_6100.pt`，但 6100 的终端 iteration block 和 Viser 最终评估尚未保存，待补。