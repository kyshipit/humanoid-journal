# artifacts

大文件不提交到 Git，仅记录路径、大小、用途。

| 文件 | 路径 | 大小 | 用途 |
|---|---|---:|---|
| `policy.onnx` | `~/unitree/unitree_rl_mjlab/deploy/robots/g1/config/policy/velocity/v1/exported/policy.onnx` | 878577 B | 预训练速度策略 |
| `deploy.yaml` | `~/unitree/unitree_rl_mjlab/deploy/robots/g1/config/policy/velocity/v1/params/deploy.yaml` | 待补 | 部署配置：PD、默认姿态、观测顺序 |
| `scene_29dof.xml` | `~/unitree/unitree_mujoco/unitree_robots/g1/scene_29dof.xml` | 待补 | MuJoCo G1 场景 |
| 录像 | `~/g1_walk.mp4` | 待补 | 路线一 20 s 行走录像 |

说明：

- `policy.onnx` 输入 `[1, 98]`，输出 `[1, 29]`。
- 开头含 `Sub`、`Div`，归一化已折进 ONNX。
- 不要提交 `model_*.pt`、`*.onnx`、`*.mp4`、`events.out.tfevents.*`。
- 如需校验，用 `sha256sum` 计算后追加到本表。