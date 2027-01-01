# 配置改动与还原

## 1. 控制器 config.yaml

路径：

```text
~/unitree/unitree_rl_mjlab/deploy/robots/g1/config/config.yaml
```

改动：注释第 11–13 行 `Mimic_Dance1_subject2` 定义。

备份：

```text
config/config.yaml.bak2
```

还原：

```bash
cp config.yaml.bak2 config.yaml
```

原因：该目录只有 `params/{dance1_subject2.npz, deploy.yaml}`，没有 `exported/policy.onnx`，启动时 `Ort::Exception` abort。

## 2. CycloneDDS 0.10.2 隔离安装

新增目录：

```text
~/dds0102/
```

命令：

```bash
pip install --no-cache-dir --target ~/dds0102 "cyclonedds==0.10.2"
```

运行时通过：

```bash
PYTHONPATH="$HOME/dds0102"
```
生效，不覆盖 `~/.local` 中的 11.1.1。

删除：

```bash
rm -rf ~/dds0102
```



## 3. 系统级持久改动

文件：

```text
/etc/ld.so.conf.d/unitree-sdk2.conf
```

内容：

```text
/opt/unitree_robotics/lib
```

已执行：

```bash
sudo ldconfig
```

注意：删除该文件会导致 `g1_ctrl` 找不到 `libddsc.so.0` 等库。
