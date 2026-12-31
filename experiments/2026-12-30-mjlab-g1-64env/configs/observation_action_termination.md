# Observation / Action / Termination（来自 play.py 日志）

## ActionManager

- `joint_pos`，shape 29

## ObservationManager

### actor（98 维）
- `base_ang_vel` (3)
- `projected_gravity` (3)
- `command` (3)
- `phase` (2)
- `joint_pos` (29)
- `joint_vel` (29)
- `actions` (29)

### critic（113 维）
- `base_lin_vel` (3)
- `base_ang_vel` (3)
- `projected_gravity` (3)
- `command` (3)
- `phase` (2)
- `joint_pos` (29)
- `joint_vel` (29)
- `actions` (29)
- `foot_height` (2)
- `foot_air_time` (2)
- `foot_contact` (2)
- `foot_contact_forces` (6)

## TerminationManager

- `time_out`（Time Out=True）
- `fell_over`（Time Out=False）

## MetricsManager

- 仅 `mean_action_acc`（因此 Viser Metrics 过滤 `error_vel_xy` 无结果）

## CommandManager

- `twist`：`UniformVelocityCommand`

## Actor 网络

```text
MLPModel(
  obs_normalizer: EmpiricalNormalization()
  distribution: GaussianDistribution()
  mlp: Linear(98,512)-ELU-Linear(512,256)-ELU-Linear(256,128)-ELU-Linear(128,29)
)
```

## Critic 网络

text

```
MLPModel(
  obs_normalizer: EmpiricalNormalization()
  mlp: Linear(113,512)-ELU-Linear(512,256)-ELU-Linear(256,128)-ELU-Linear(128,1)
)
```

## Event / 随机化（play 日志）

- reset：`reset_base`、`reset_robot_joints`、`randomize_terrain`
- startup：`foot_friction`、`encoder_bias`、`base_com`
- domain randomization fields：`geom_friction`、`body_ipos`、`body_subtreemass`、`dof_invweight0`、`body_invweight0`、`tendon_length0`、`tendon_invweight0`、`actuator_acc0`