# -*- coding: utf-8 -*-
"""
雨姐模拟器 - 回车加速版
"""

import os
import sys
import time
import random
from enum import Enum

class Character(Enum):
    YUJIE = "雨姐"
    NANNIANG = "男娘"

class GameState(Enum):
    PLAYING = "游戏中"
    ENDING = "结局"

class YuJieGame:
    def __init__(self):
        self.character = None
        self.love_points = 0
        self.max_love = 100
        self.state = GameState.PLAYING
        self.conversation_count = 0
        self.enter_count = 0  # 回车计数
        self.speed_level = 1  # 速度等级
        self.c_enters_needed = 50  # C雨姐需要的回车次数
        
        # 雨姐的经典语录
        self.yujie_lines = [
            "带派不老铁？",
            "咋的啦老弟？",
            "整不整？",
            "必须滴！",
            "干就完了！",
            "妥妥滴！",
            "安排！",
            "没毛病！",
            "老铁没毛病！",
            "支棱起来！",
            "哎呀妈呀！",
            "嘎嘎好使！",
            "杠杠滴！",
            "嗷嗷叫！",
            "咔咔就是干！"
        ]
        
        # 加速提示
        self.speed_messages = {
            1: "💨 速度：正常",
            2: "⚡ 速度：快了一点",
            3: "🔥 速度：越来越快",
            4: "💫 速度：根本停不下来",
            5: "🎯 速度：要起飞了！"
        }
        
        # 对话历史
        self.history = []
        
        # 当前模式
        self.current_mode = "normal"  # normal, c_mode
    
    def clear_screen(self):
        """清屏"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_banner(self):
        """打印游戏标题"""
        banner = """
╔══════════════════════════════════════╗
║    雨姐模拟器 - 回车加速版 v2.0       ║
║         (纯属娱乐，请勿当真)          ║
╚══════════════════════════════════════╝
        """
        print(banner)
    
    def print_character_select(self):
        """角色选择界面"""
        self.print_banner()
        print("\n🎮 请选择你的角色：")
        print("=" * 40)
        print("1. 🧑 雨姐（回车加速模式）")
        print("2. 👤 男娘（待开发）")
        print("=" * 40)
    
    def select_character(self):
        """选择角色"""
        while True:
            self.print_character_select()
            choice = input("\n请输入数字选择 (1-2): ").strip()
            
            if choice == "1":
                self.character = Character.YUJIE
                self.start_yujie_story()
                break
            elif choice == "2":
                self.character = Character.NANNIANG
                print("\n❌ 男娘剧情开发中，敬请期待！")
                time.sleep(2)
                continue
            else:
                print("\n❌ 输入错误，请重新选择！")
                time.sleep(1)
    
    def draw_progress_bar(self, current, total, width=30):
        """绘制进度条（带动画效果）"""
        filled = int(width * current / total)
        
        # 根据速度等级改变进度条样式
        if self.current_mode == "c_mode":
            bar = '💓' * filled + '💔' * (width - filled)
        else:
            if self.speed_level == 1:
                bar = '█' * filled + '░' * (width - filled)
            elif self.speed_level == 2:
                bar = '▓' * filled + '░' * (width - filled)
            elif self.speed_level == 3:
                bar = '🔥' * filled + '░' * (width - filled)
            elif self.speed_level == 4:
                bar = '⚡' * filled + '░' * (width - filled)
            else:
                bar = '💫' * filled + '░' * (width - filled)
        
        percentage = (current / total) * 100
        return f"{bar} {percentage:.1f}%"
    
    def update_speed(self):
        """更新速度等级"""
        self.enter_count += 1
        
        # 每10次回车提升一个速度等级
        if self.enter_count % 10 == 0:
            self.speed_level = min(5, self.speed_level + 1)
    
    def print_yujie_dialog(self, text, with_progress=True, special_effect=False):
        """打印雨姐的对话气泡"""
        print("\n" + "=" * 60)
        
        # 雨姐头像和名字
        if self.current_mode == "c_mode":
            print("💓 雨姐(兴奋): ", end="")
        else:
            print("🧑 雨姐: ", end="")
        
        # 特殊效果模式（C雨姐时）
        if special_effect:
            for i, char in enumerate(text):
                print(char, end='', flush=True)
                # 随着进度加快输出速度
                delay = max(0.01, 0.1 - (self.enter_count / 500))
                time.sleep(delay)
        else:
            # 正常逐字打印，但随速度加快
            for char in text:
                print(char, end='', flush=True)
                delay = max(0.01, 0.05 - (self.speed_level * 0.008))
                time.sleep(delay)
        
        # 显示进度条
        if with_progress:
            if self.current_mode == "c_mode":
                progress = self.draw_progress_bar(self.enter_count, self.c_enters_needed)
                print(f"  {progress}")
            else:
                progress = self.draw_progress_bar(self.love_points, self.max_love)
                print(f"  {progress}")
        else:
            print()
        
        # 显示速度提示
        if self.speed_level > 1 and self.current_mode != "c_mode":
            print(f"💨 {self.speed_messages[self.speed_level]}")
        
        print("=" * 60)
        
        # 添加到历史
        self.history.append(("雨姐", text))
    
    def print_player_dialog(self, text):
        """打印玩家的对话"""
        if text == "":
            print(f"\n👤 你: [按下了回车] (第{self.enter_count}次)")
            self.history.append(("你", f"[回车] 第{self.enter_count}次"))
        else:
            print(f"\n👤 你: {text}")
            self.history.append(("你", text))
    
    def increase_love(self):
        """增加好感度"""
        self.love_points += 5
        if self.love_points > self.max_love:
            self.love_points = self.max_love
    
    def start_yujie_story(self):
        """开始雨姐剧情"""
        self.clear_screen()
        self.print_banner()
        
        print("\n🎭 你选择了雨姐...")
        time.sleep(1)
        
        print("\n📢 游戏提示：")
        print("- 按回车可以快速推进对话")
        print("- 连续回车会越来越快！")
        print("- 达到100好感度触发结局选择")
        time.sleep(2)
        
        # 开场白
        self.print_yujie_dialog("带派不老铁？", with_progress=False)
        
        # 主游戏循环
        while self.state == GameState.PLAYING:
            try:
                # 玩家输入（直接回车就是空字符串）
                player_input = input("\n💬 输入回复或直接按回车: ").strip()
                
                if player_input.lower() == '/quit':
                    print("\n👋 感谢游玩，再见！")
                    sys.exit(0)
                elif player_input.lower() == '/menu':
                    break
                elif player_input.lower() == '/history':
                    self.show_history()
                    continue
                elif player_input.lower() == '/speed':
                    print(f"\n当前速度等级: {self.speed_level}")
                    print(self.speed_messages[self.speed_level])
                    continue
                
                # 记录玩家对话
                self.print_player_dialog(player_input)
                
                # 如果是回车（空输入），更新速度
                if player_input == "":
                    self.update_speed()
                
                # 增加好感度
                self.increase_love()
                
                # 随机选择雨姐的回复
                if random.random() < 0.7:  # 70%经典语录
                    response = random.choice(self.yujie_lines)
                else:
                    if player_input:
                        response = f"{random.choice(self.yujie_lines)} 你说'{player_input[:10]}...'啊，没毛病！"
                    else:
                        response = f"{random.choice(self.yujie_lines)} 光按回车干啥，说点啥呗！"
                
                # 雨姐回复
                self.print_yujie_dialog(response)
                
                # 检查是否达到结局条件
                if self.love_points >= self.max_love:
                    self.show_yujie_ending()
                    
            except KeyboardInterrupt:
                print("\n\n👋 游戏被中断，再见！")
                sys.exit(0)
            except Exception as e:
                print(f"\n❌ 发生错误: {e}")
    
    def show_history(self):
        """显示对话历史"""
        print("\n📜 对话历史：")
        print("-" * 40)
        for speaker, text in self.history[-10:]:
            if len(text) > 30:
                text = text[:30] + "..."
            print(f"{speaker}: {text}")
        print("-" * 40)
    
    def show_yujie_ending(self):
        """显示雨姐结局"""
        self.state = GameState.ENDING
        
        self.print_yujie_dialog("哎呀妈呀，好感度满啦！老弟想干啥？", with_progress=False)
        time.sleep(1)
        
        print("\n🎯 请选择你的结局：")
        print("=" * 40)
        print("1. 💋 C雨姐 (回车50次加速模式)")
        print("2. 👣 吃雨姐大汗脚")
        print("=" * 40)
        
        while True:
            choice = input("\n请输入数字选择 (1-2): ").strip()
            
            if choice == "1":
                self.ending_c_yujie_accelerator()
                break
            elif choice == "2":
                self.ending_eat_feet()
                break
            else:
                print("❌ 输入错误，请重新选择！")
    
    def ending_c_yujie_accelerator(self):
        """结局1：C雨姐 - 回车加速版"""
        self.clear_screen()
        print("\n" + "💓" * 50)
        print("               C雨姐加速模式")
        print("💓" * 50)
        
        time.sleep(1)
        
        # 重置回车计数
        self.enter_count = 0
        self.speed_level = 1
        self.current_mode = "c_mode"
        
        print("\n📢 加速模式说明：")
        print("- 狂按回车吧！越快越好！")
        print(f"- 需要按满 {self.c_enters_needed} 次")
        print("- 速度会越来越快！")
        time.sleep(2)
        
        # 进入加速循环
        while self.enter_count < self.c_enters_needed:
            try:
                remaining = self.c_enters_needed - self.enter_count
                
                # 根据剩余次数显示不同的提示
                if remaining > 30:
                    prompt = f"\n💓 继续按回车！还差{remaining}次 (当前速度:{self.speed_level})"
                elif remaining > 20:
                    prompt = f"\n🔥 加油！还差{remaining}次 (速度:{self.speed_level})"
                elif remaining > 10:
                    prompt = f"\n⚡ 快了！还差{remaining}次 (速度:{self.speed_level})"
                elif remaining > 5:
                    prompt = f"\n💫 马上就好！还差{remaining}次 (速度:{self.speed_level})"
                else:
                    prompt = f"\n🎯 最后{remaining}次！冲啊！"
                
                # 等待回车
                input(prompt)
                
                # 更新计数和速度
                self.enter_count += 1
                self.update_speed()
                
                # 显示进度条
                self.draw_progress_bar(self.enter_count, self.c_enters_needed)
                print(f" 已完成: {self.enter_count}/{self.c_enters_needed}")
                
            except KeyboardInterrupt:
                print("\n\n👋 加速中断")
                return
        
        # 达到50次，触发结局
        self.ending_c_yujie_final()
    
    def ending_c_yujie_final(self):
        """C雨姐最终结局"""
        self.clear_screen()
        
        print("\n" + "✨" * 50)
        time.sleep(0.5)
        
        # 雨姐的最终话语（带特殊效果）
        self.print_yujie_dialog(
            "啊~好爽，出来了！", 
            with_progress=False, 
            special_effect=True
        )
        
        time.sleep(1)
        
        # 胜利动画
        print("\n" + "🎉" * 50)
        print(" " * 15 + "★ 你 胜 利 了 ★")
        print("🎉" * 50)
        
        # 彩蛋：根据最终速度显示评价
        if self.speed_level >= 5:
            print("\n🏆 传说级手速！你是电竞赛车手吗？")
        elif self.speed_level >= 4:
            print("\n⚡ 超凡手速！单身二十年？")
        elif self.speed_level >= 3:
            print("\n🔥 不错嘛，很有节奏感")
        else:
            print("\n👌 稳扎稳打，完成了目标")
        
        print(f"\n📊 最终数据：")
        print(f"   - 总回车次数：{self.enter_count}")
        print(f"   - 最高速度：等级{self.speed_level}")
        print(f"   - 用时：{self.enter_count * 0.5:.1f}秒")
        
        self.show_ending_options()
    
    def ending_eat_feet(self):
        """结局2：吃大汗脚"""
        self.clear_screen()
        print("\n" + "☠" * 50)
        print("                    结局2：中毒身亡")
        print("☠" * 50)
        
        time.sleep(1)
        print("\n👣 你吃了雨姐的大汗脚...")
        time.sleep(1)
        
        # 中毒动画
        for i in range(3):
            print("💀 " * (i + 1))
            time.sleep(0.5)
        
        print("\n⚰️  你中毒身亡了...")
        
        print("\n" + "☠" * 50)
        print("            GAME OVER - 你 死 了")
        print("☠" * 50)
        
        self.show_ending_options()
    
    def show_ending_options(self):
        """显示结局后的选项"""
        print("\n📋 后续选项：")
        print("1. 🔄 重新开始")
        print("2. 🚪 退出游戏")
        
        while True:
            choice = input("\n请选择 (1-2): ").strip()
            
            if choice == "1":
                self.reset_game()
                self.start_yujie_story()
                break
            elif choice == "2":
                print("\n👋 感谢游玩，再见！")
                sys.exit(0)
            else:
                print("❌ 输入错误，请重新选择！")
    
    def reset_game(self):
        """重置游戏"""
        self.love_points = 0
        self.state = GameState.PLAYING
        self.conversation_count = 0
        self.enter_count = 0
        self.speed_level = 1
        self.current_mode = "normal"
        self.history = []
        self.clear_screen()
    
    def run(self):
        """运行游戏主循环"""
        while True:
            self.select_character()


def main():
    """主函数"""
    game = YuJieGame()
    
    try:
        game.run()
    except KeyboardInterrupt:
        print("\n\n👋 游戏被中断，再见！")
    except Exception as e:
        print(f"\n❌ 发生未知错误: {e}")
        print("请重新启动游戏。")


if __name__ == "__main__":
    main()