import numpy as np
from PIL import Image

def generate_mandelbrot_gif():
    # --- 1. 基本参数设置 ---
    width, height = 1000, 1000      # 画面分辨率
    max_iter = 200                # 最大迭代次数 (越大细节越丰富，但更慢)
    frames_count =300             # 生成的 GIF 帧数
    
    # 锁定一个极具观赏性的目标点："海马谷" (Seahorse Valley) 附近
    center_x = -0.743643887037158
    center_y = 0.131825904205311
    
    # 初始视野宽度和缩放系数
    zoom = 2.5
    zoom_factor = 0.85 # 每帧缩小到原来的 85%

    frames = []

    print("开始渲染曼德勃罗集 GIF...")

    # --- 2. 逐帧渲染 ---
    for i in range(frames_count):
        print(f"正在渲染第 {i+1}/{frames_count} 帧 (Zoom: {zoom:.5f})...")
        
        # 使用 numpy 生成 X 和 Y 的坐标矩阵
        x = np.linspace(center_x - zoom/2, center_x + zoom/2, width)
        y = np.linspace(center_y - zoom/2, center_y + zoom/2, height)
        X, Y = np.meshgrid(x, y)
        
        # 将 X 和 Y 组合成复数矩阵 C
        C = X + 1j * Y
        Z = np.zeros_like(C)
        
        # 记录每个像素点逃逸时的迭代次数
        iterations = np.zeros(C.shape, dtype=int)
        
        # --- 3. 核心迭代 (NumPy 向量化魔法) ---
        for n in range(max_iter):
            # 找到还没有逃逸的点 (距离平方小于 4)
            mask = np.abs(Z) <= 2
            
            # 只对没有逃逸的点进行计算 Z = Z^2 + C
            Z[mask] = Z[mask]**2 + C[mask]
            
            # 记录仍在集合内的点的迭代次数
            iterations[mask] = n
            
        # --- 4. 迷幻上色算法 ---
        # 使用正弦波函数 (Sine wave) 将迭代次数映射为平滑的 RGB 颜色
        # 不同的相位差 (+2, +4) 会产生非常酷的渐变色
        R = (np.sin(0.1 * iterations) * 127 + 128).astype(np.uint8)
        G = (np.sin(0.1 * iterations + 2) * 127 + 128).astype(np.uint8)
        B = (np.sin(0.1 * iterations + 4) * 127 + 128).astype(np.uint8)
        
        # 在曼德勃罗集内部的点（从未逃逸的点），强制涂成黑色
        internal_points = iterations == (max_iter - 1)
        R[internal_points], G[internal_points], B[internal_points] = 0, 0, 0
        
        # 将 RGB 通道合并为一张图像
        img_array = np.stack((R, G, B), axis=-1)
        img = Image.fromarray(img_array)
        frames.append(img)
        
        # 为下一帧缩小视野
        zoom *= zoom_factor

    # --- 5. 导出 GIF ---
    print("正在打包导出 GIF...")
    frames[0].save(
        'mandelbrot_zoom.gif',
        save_all=True,
        append_images=frames[1:],
        duration=100,  # 每帧停留时间 (毫秒)
        loop=0         # 0 代表无限循环
    )
    print("搞定！快去查看 mandelbrot_zoom.gif 吧！")

if __name__ == "__main__":
    generate_mandelbrot_gif()