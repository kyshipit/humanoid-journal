每条决策编号，例如：

- D-001：选 `unitree_rl_mjlab`，理由：WSL2+3060 6GB 下依赖较轻，且已有 `policy.onnx` 导出；证据：安装日志/目录清单。
- D-002：用 `warp-lang+cu12` 而非升级 Windows 驱动；证据：错误日志+修复验证。
- D-003：`num_envs=64`；证据：实际显存/速度日志；待验证是否足够。
- D-004：训练继续期间不开 play/Viser，避免资源竞争；待验证 Steps/s 变化原因。
- D-005：中途 model_4200 判定为“站立/无双脚交替”，依据 Contact points/forces 截图；最终结论等最新 checkpoint。