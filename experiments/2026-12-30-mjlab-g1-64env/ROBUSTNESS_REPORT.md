# ROBUSTNESS_REPORT

## 环境与依赖

- WSL2 Ubuntu 22.04，RTX 3060 Laptop 6GB，驱动 546.30 / CUDA 12.3。
- Warp 1.19.0+cu12，CUDA Toolkit 12.9，驱动 12.3：可初始化 `cuda:0`。
- 警告：`CUDA Graphs disabled: driver 12.3 < 12.4`，性能降级，未阻断训练。
- 警告：`MULTICCD ... At most 1 contact ... CYLINDER/CYLINDER/BOX/MESH`，mjwarp 已知接触限制；未量化对当前任务影响。

## 训练吞吐

- iter 833：648 steps/s，Collection 2.160s，Learning 0.210s。
- iter 4613：341 steps/s，Collection 4.278s，Learning 0.222s。
- iter 4920：348 steps/s，Collection 4.197s，Learning 0.215s。
- CSV `Perf__total_fps` 尾部（Step 5687/5703/5706）：346 / 343 / 339。
- 下降与 episode 变长同时发生；是否受同时开 `play.py/Viser` 影响未验证。标记待验证。

## Viser / 评估限制

- Viser 显示 `Actual RT: 0.14x (7 FPS)` 或 `0.17x (9 FPS)`，属浏览器渲染瓶颈，不代表训练 FPS。
- `<MetricsManager> contains 1 active terms`，仅 `mean_action_acc`；训练日志中的 `Metrics/twist/error_vel_xy` 未注册进 Viser Metrics，Filter 无结果显示属正常。
- `screenshots/` 中已有 Episode_Reward 部分截图、Episode_Termination、Train 等 CSV 尾部；TensorBoard 分组实际包含 `Train__mean_episode_length`、`Train__mean_reward` 等 CSV。

## 接触/行为证据

- `model_4200.pt`：Twist Enable、`lin_vel_x=0.5`、Track camera off、Contact points/forces 打开；画面显示双脚持续接触，无交替摆动相，相对地面网格无明显位移。详见 `PLAY_EVAL.md`。

## 未做/待验证

- `model_6100.pt` 的 Viser 评估。
- `policy.onnx` 输入输出、归一化、观测顺序、动作缩放检查。
- MuJoCo Sim2Sim。
- 真机部署。