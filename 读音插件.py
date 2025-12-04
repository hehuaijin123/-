import pyttsx3
import time
import threading
import queue


class WordPronunciationPlayer:
    def __init__(self):
        self.engine = None
        self.is_playing = False
        self.current_speed = 1.0
        self.current_interval = 1.0
        self.word_queue = queue.Queue()
        self.speech_completed = True

    def init_engine(self):
        """初始化语音引擎"""
        try:
            self.engine = pyttsx3.init()

            # 设置事件回调
            self.engine.connect('started-utterance', self.on_start)
            self.engine.connect('finished-utterance', self.on_finish)

            # 设置英式发音（如果系统支持）
            voices = self.engine.getProperty('voices')
            uk_voice_found = False
            for voice in voices:
                if 'english' in voice.name.lower() and ('uk' in voice.name.lower() or 'british' in voice.name.lower()):
                    self.engine.setProperty('voice', voice.id)
                    print(f"使用英式发音: {voice.name}")
                    uk_voice_found = True
                    break

            if not uk_voice_found:
                # 如果没有找到英式发音，使用第一个英语发音
                for voice in voices:
                    if 'english' in voice.name.lower():
                        self.engine.setProperty('voice', voice.id)
                        print(f"使用英语发音: {voice.name}")
                        break
                else:
                    # 如果连英语发音都没找到，使用默认发音
                    print("使用默认发音")

            # 设置初始参数
            self.engine.setProperty('rate', 150)
            return True
        except Exception as e:
            print(f"初始化语音引擎失败: {e}")
            return False

    def on_start(self, name):
        """开始发音回调"""
        pass

    def on_finish(self, name, completed):
        """发音完成回调"""
        self.speech_completed = True

    def set_speed(self, speed):
        """设置播放倍速 (0.5-2.0)"""
        self.current_speed = max(0.5, min(2.0, speed))
        if self.engine:
            rate = 150 * self.current_speed
            self.engine.setProperty('rate', rate)

    def set_interval(self, interval):
        """设置单词间隔时长 (秒)"""
        self.current_interval = max(0.5, min(5.0, interval))

    def speak_word(self, word):
        """朗读单个单词"""
        if self.engine:
            self.speech_completed = False
            self.engine.say(word, word)
            self.engine.startLoop(False)

            # 等待语音播放完成
            start_time = time.time()
            while not self.speech_completed and (time.time() - start_time) < 10:  # 最多等待10秒
                self.engine.iterate()
                time.sleep(0.1)

            self.engine.endLoop()

    def play_words(self, words):
        """播放单词列表"""
        if not self.init_engine():
            print("无法初始化语音引擎，请检查系统语音支持")
            return

        self.is_playing = True
        total_words = len(words)

        print("开始播放单词...")

        for i, word in enumerate(words, 1):
            if not self.is_playing:
                break

            print(f"播放第 {i}/{total_words} 个单词: {word}")
            self.speak_word(word.strip())

            # 最后一个单词后不等待
            if i < total_words and self.is_playing:
                time.sleep(self.current_interval)

        self.is_playing = False
        print("播放完成！")

    def stop_playing(self):
        """停止播放"""
        self.is_playing = False
        if self.engine:
            self.engine.stop()


def main():
    player = WordPronunciationPlayer()

    print("=== 单词发音程序 (修复版) ===")
    print("支持功能：")
    print("- 自定义单词列表")
    print("- 调节播放倍速 (0.5-2.0)")
    print("- 调节单词间隔 (0.5-5.0秒)")
    print("- 系统语音引擎 (无需网络)")
    print()

    # 输入单词
    word_input = input("请输入要朗读的单词（用空格或逗号分隔）: ")
    words = [word.strip() for word in word_input.replace(',', ' ').split() if word.strip()]

    if not words:
        print("没有输入有效的单词！")
        return

    print(f"已输入 {len(words)} 个单词: {', '.join(words)}")
    print()

    # 设置参数
    try:
        speed = float(input("请输入播放倍速 (0.5-2.0，默认1.0): ") or "1.0")
        player.set_speed(speed)

        interval = float(input("请输入单词间隔时长 (0.5-5.0秒，默认1.0): ") or "1.0")
        player.set_interval(interval)
    except ValueError:
        print("输入无效，使用默认参数")

    print()
    print("参数设置:")
    print(f"- 播放倍速: {player.current_speed}")
    print(f"- 单词间隔: {player.current_interval}秒")
    print()

    # 开始播放
    input("按回车键开始播放，播放过程中可按Ctrl+C停止...")

    try:
        player.play_words(words)

    except KeyboardInterrupt:
        print("\n停止播放...")
        player.stop_playing()

    print("程序结束")


if __name__ == "__main__":
    main()