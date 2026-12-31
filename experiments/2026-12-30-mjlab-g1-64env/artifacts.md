# artifacts

训练目录：

```text
unitree_rl_mjlab/logs/rsl_rl/g1_velocity/2026-12-30_12-22-26/
```

## 关键产物

| 文件                                          | 大小 | 时间         | sha256 / 备注                                                |
| :-------------------------------------------- | :--- | :----------- | :----------------------------------------------------------- |
| `model_0.pt`                                  | 5.3M | 30 Dec 12:28 | 早期                                                         |
| `model_4200.pt`                               | 5.3M | 30 Dec 17:29 | 已做 Viser 中途评估                                          |
| `model_6100.pt`                               | 5.3M | 30 Dec 19:41 | 目录清单最新 checkpoint；最终评估待补                        |
| `policy.onnx`                                 | 879k | 30 Dec 19:41 | sha256 `9e3ca5a34bed6a2687a5fe254ea83247903e5c72bb82bf961d0ab0c4756a15fb` |
| `events.out.tfevents.1798604922.verba.2026.0` | 14M  | 30 Dec 19:46 | TensorBoard events                                           |
| `params/`                                     | -    | 30 Dec 12:28 | 已复制到 `configs/params/`（`agent.yaml`、`env.yaml`）       |

## 保留策略

- 当前不提交大文件到 Git。
- 建议只保留关键 checkpoint（`model_4200.pt`、`model_6100.pt`）和 `policy.onnx`；其余 `model_*.pt`（每个约 5.3M，约 60 个）可清理。
- 清理前确认不再需要中间 checkpoint 对比。