import tkinter as tk
from tkinter import Canvas
import random
import math
from pynput import mouse
from pynput.keyboard import Controller, Key
import pyautogui
import threading
import time

class ShimejiPet:
    def __init__(self, root):
        self.root = root
        self.root.title("Shimeji Pet")
        self.root.geometry("400x300")
        self.root.configure(bg='white')
        
        # 寵物位置
        self.pet_x = 200
        self.pet_y = 150
        self.pet_width = 50
        self.pet_height = 50
        
        # 滑鼠位置
        self.mouse_x = 0
        self.mouse_y = 0
        
        # 速度
        self.vel_x = 0
        self.vel_y = 0
        self.speed = 5
        
        # Canvas
        self.canvas = Canvas(root, bg='white', highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # 繪製寵物
        self.pet = self.canvas.create_oval(
            self.pet_x - self.pet_width//2,
            self.pet_y - self.pet_height//2,
            self.pet_x + self.pet_width//2,
            self.pet_y + self.pet_height//2,
            fill='lightblue', outline='blue', width=2
        )
        
        # 眼睛
        self.eye1 = self.canvas.create_oval(
            self.pet_x - 15, self.pet_y - 10,
            self.pet_x - 10, self.pet_y - 5,
            fill='black'
        )
        self.eye2 = self.canvas.create_oval(
            self.pet_x + 10, self.pet_y - 10,
            self.pet_x + 15, self.pet_y - 5,
            fill='black'
        )
        
        # 嘴巴
        self.mouth = self.canvas.create_arc(
            self.pet_x - 10, self.pet_y,
            self.pet_x + 10, self.pet_y + 15,
            start=0, extent=180, fill='pink'
        )
        
        # 滑鼠監聽器
        self.listener = mouse.Listener(on_move=self.on_mouse_move)
        self.listener.start()
        
        # 鍵盤控制器
        self.keyboard = Controller()
        
        # 開始動畫迴圈
        self.animate()
        
    def on_mouse_move(self, x, y):
        """監聽滑鼠移動"""
        self.mouse_x = x
        self.mouse_y = y
    
    def animate(self):
        """動畫迴圈"""
        # 計算方向
        dx = self.mouse_x - self.pet_x
        dy = self.mouse_y - self.pet_y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > 10:
            # 跟隨滑鼠
            self.vel_x = (dx / distance) * self.speed
            self.vel_y = (dy / distance) * self.speed
        else:
            # 隨機移動
            if random.random() < 0.02:
                angle = random.random() * 2 * math.pi
                self.vel_x = math.cos(angle) * self.speed
                self.vel_y = math.sin(angle) * self.speed
        
        # 更新位置
        self.pet_x += self.vel_x
        self.pet_y += self.vel_y
        
        # 邊界檢查
        if self.pet_x < 25:
            self.pet_x = 25
            self.vel_x = abs(self.vel_x)
        if self.pet_x > 375:
            self.pet_x = 375
            self.vel_x = -abs(self.vel_x)
        if self.pet_y < 25:
            self.pet_y = 25
            self.vel_y = abs(self.vel_y)
        if self.pet_y > 275:
            self.pet_y = 275
            self.vel_y = -abs(self.vel_y)
        
        # 更新圖形位置
        self.canvas.coords(
            self.pet,
            self.pet_x - self.pet_width//2,
            self.pet_y - self.pet_height//2,
            self.pet_x + self.pet_width//2,
            self.pet_y + self.pet_height//2
        )
        
        # 更新眼睛位置
        self.canvas.coords(
            self.eye1,
            self.pet_x - 15, self.pet_y - 10,
            self.pet_x - 10, self.pet_y - 5
        )
        self.canvas.coords(
            self.eye2,
            self.pet_x + 10, self.pet_y - 10,
            self.pet_x + 15, self.pet_y - 5
        )
        
        # 更新嘴巴位置
        self.canvas.coords(
            self.mouth,
            self.pet_x - 10, self.pet_y,
            self.pet_x + 10, self.pet_y + 15
        )
        
        # 隨機點擊
        if random.random() < 0.001:
            self.click_at_mouse()
        
        # 繼續動畫
        self.root.after(50, self.animate)
    
    def click_at_mouse(self):
        """在滑鼠位置點擊"""
        try:
            pyautogui.click(self.mouse_x, self.mouse_y)
        except:
            pass

if __name__ == "__main__":
    root = tk.Tk()
    pet = ShimejiPet(root)
    root.mainloop()