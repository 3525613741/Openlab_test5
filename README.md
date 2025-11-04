# Openlab_test5

## 项目设置与运行指南

### 1. 创建并激活虚拟环境

我们强烈建议使用虚拟环境来管理项目依赖，以避免全局 Python 环境的冲突。

**创建虚拟环境**
在项目根目录下执行以下命令，创建一个名为 `myenv` 的虚拟环境文件夹。

```bash
python -m venv myenv
```

**激活虚拟环境**
在不同系统下：

- **Windows:**

```bash
.\myenv\Scripts\activate
```

- **macOS / Linux:**

```bash
source myenv/bin/activate
```

激活成功后，命令行提示符前通常会显示 `(myenv)`。
![alt text](image/image-2.png)

#### 2. 安装项目依赖

确保你已经在虚拟环境中（命令行提示符前有 `(myenv)`），然后运行以下命令来安装所有必需的包。

```bash
pip install -r requirements.txt
```

#### 3. 配置 VSCode 的 Python 解释器

为了让 VSCode 正确使用项目中的虚拟环境，请将工作区的 Python 解释器设置为虚拟环境中的 Python。

1. 在 VSCode 中打开项目文件夹。
2. 使用快捷键 `Ctrl+Shift+P` (Windows/Linux) 或 `Cmd+Shift+P` (macOS) 打开命令面板。
3. 输入并选择 **`Python: Select Interpreter`**。
4. 从弹出的列表中选择指向 `myenv` 虚拟环境的解释器，其路径通常为：`./myenv/bin/python`

您也可以通过界面操作：点击 VSCode 底部状态栏的 Python 版本号，然后选择正确的解释器。

![alt](image/image.png)

![alt](image/image-1.png)

#### 4. 启动后端服务

main.py中有一个USE_FILE_STORAGE参数，可以决定使用文件存储版本还是数据库版本的接口。若：

```python
USE_FILE_STORAGE = True
```

则代表启用文件存储版本的接口。

完成以上所有配置后，可以通过以下命令启动后端服务:

```bash
python backend/main.py
```

---

**总结与注意事项：**

1. **创建环境** -> **激活环境** -> **安装依赖** -> **配置 IDE** -> **运行项目**。
2. 请始终在虚拟环境激活的状态下安装依赖或运行项目。
3. 不必局限于给出的方法，你可以自由增加新的函数。
