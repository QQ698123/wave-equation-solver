# 一维/二维波动方程求解器
## 运行环境
推荐使用conda环境 `sci-comp`
依赖库：numpy、matplotlib、imageio

## 依赖安装
```bash
pip install numpy matplotlib imageio
```

## 启动方式
```bash
python main.py
```

## 项目目录结构
```plaintext
├── data/        # 存放仿真生成的波动动画GIF
├── doc/         # 存放设计说明文档、AI对话记录
├── src/         # 全部核心Python源码
├── main.py      # 程序入口
├── README.md    # 项目说明文件
└── LICENSE      # MIT开源协议
```

## 程序核心设计特点 
1. 抽象基类+继承复用:顶层抽象父类BaseWaveSolver封装公共参数、初始化、结果存储、CFL 校验逻辑；一维、二维求解器仅重写各自维度专属迭代求解逻辑，大幅减少重复代码。
2. 简单工厂模式解耦:通过SolverFactory统一创建求解器实例，外部主程序无需手动实例化子类；后续拓展三维求解器仅新增子类、修改工厂，无需改动主入口代码。 
3. 内置CFL数值稳定性校验:一维、二维分别实现对应维度的CFL判据校验,不满足稳定条件时自动抛出警告，提前规避数值仿真发散问题。
4. 自动化可视化输出:内置独立绘图工具类PlotTool，仿真结束后自动生成一维曲线演化GIF、二维平面波扩散GIF,保存至data文件夹。