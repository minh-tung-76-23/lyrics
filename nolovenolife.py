import os
from animation_plus import *

# Chỉnh lệch toàn bài: chữ ra SỚM hơn nhạc -> tăng OFFSET (vd 0.2), TRỄ -> giảm
OFFSET = 0.0
# True = chữ màu, False = chữ trắng
COLOR = True
set_color(COLOR)
# True = tô vàng tên riêng (từ viết hoa giữa câu)
ACCENT = False
set_accent(ACCENT)
# True = hiện chữ ký Shinn🐣 ở đầu (và sau [clear])
SIGN = False

# Phát nhạc từ giây thứ START của bài
START = 0.0

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7559207581743467784.mp3'), offset=OFFSET)

LINES = [
    [('Có', 0.0), ('1000', 0.59), ('lý', 0.74), ('do', 1.0), ('để', 1.08), ('phải', 1.26), ('ghen', 1.4)],
    [('Nhưng', 1.66), ('em', 1.94), ('không', 2.26)],
    [('Em', 2.62), ('up', 2.94), ('hình', 3.18), ('biết', 3.36), ('chắc', 3.5), ('anh', 3.68), ('phải', 3.84), ('xem', 4.02)],
    [('Và', 4.24), ('đặc', 4.4), ('biệt', 4.54), ('phải', 4.7), ('khen', 4.98)],
    [('Sau', 5.1), ('mỗi', 5.28), ('lần', 5.48), ('xem', 5.56), ('xong', 5.82)],
    [('Anh', 6.16), ('luôn', 6.44), ('muốn', 6.62), ('cài', 6.91), ('cho', 6.96), ('em', 7.16), ('thêm', 7.3), ('cúc', 7.59)],
    [('Khi', 8.08), ('có', 8.16), ('thằng', 8.42), ('con', 8.58), ('trai', 8.74), ('nào', 8.96), ('đi', 9.04), ('qua', 9.28)],
    [('Vì', 9.46), ('em', 9.64), ('và', 9.86), ('anh', 10.02), ('luôn', 10.16), ('muốn', 10.36), ('chuyện', 10.52), ('mình', 10.68), ('nghiêm', 10.8), ('túc', 11.08)],
    [('Không', 11.38), ('phải', 11.7), ('just', 11.88), ('a', 12.04), ('game', 12.26), ('như', 12.36), ('fifa', 12.48)],
    [('Em', 12.96), ('làm', 13.4), ('cho', 13.62), ('mọi', 13.82), ('bài', 13.98), ('nhạc', 14.1), ('chia', 14.3), ('tay', 14.5)],
    [('Mà', 14.68), ('anh', 14.84), ('đã', 15.08), ('từng', 15.2), ('viết', 15.4), ('nó', 15.56), ('trở', 15.7), ('nên', 15.92), ('vô', 16.06), ('nghĩa', 16.28)],
    [('Hai', 16.62), ('bờ', 16.92), ('môi', 17.1), ('chạm', 17.28), ('nhau', 17.42), ('vào', 17.62), ('khuya', 17.74), ('nay', 18.02)],
    [('Mình', 18.14), ('ăn', 18.34), ('cho', 18.48), ('thật', 18.64), ('bốc', 18.86), ('nên', 19.0), ('chẳng', 19.16), ('cần', 19.36), ('tô', 19.5), ('nĩa', 19.7)],
    [('Em', 20.92), ('luôn', 21.32), ('tự', 21.44), ('tin', 21.82)],
    [('thu', 22.46), ('hút', 22.66)],
    [('Điểm', 22.88), ('số', 23.22), ('luôn', 23.36), ('nằm', 23.56), ('ở', 23.72), ('top', 23.82), ('đầu', 24.12)],
    [('Lần', 24.4), ('đầu', 24.7), ('gặp', 24.92), ('thì', 25.16), ('anh', 25.24), ('đã', 25.42), ('nhìn', 25.56), ('thấu', 25.76)],
    [('Và', 25.96), ('cũng', 26.08), ('chẳng', 26.24), ('cần', 26.42), ('giấu', 26.66), ('là', 26.88), ('hai', 27.02), ('ta', 27.22), ('khớp', 27.34), ('màu', 27.68)],
    [('Em', 28.1), ('vẫn', 28.3), ('hay', 28.4), ('còn', 28.56), ('giận', 28.7), ('anh', 28.84), ('khi', 29.0), ('mà', 29.14), ('xem', 29.32), ('qua', 29.56)],
    [('Về', 29.86), ('những', 30.02), ('gì', 30.18), ('mà', 30.34), ('anh', 30.5), ('nói', 30.64), ('ở', 30.76), ('trên', 30.76), ('camera', 31.04)],
    [('Hứa', 31.66), ('với', 32.18), ('em', 32.28), ('anh', 32.42), ('có', 32.52), ('thể', 32.64), ('đảm', 32.8), ('bảo', 33.1)],
    [('Tất', 33.3), ('cả', 33.46), ('thứ', 33.58), ('có', 33.76), ('thể', 33.94), ('ghen', 34.18), ('đều', 34.28), ('trên', 34.32), ('camera', 34.62)],
    [('Bên', 36.18), ('nhau', 36.54), ('ta', 36.78), ('còn', 36.9), ('không', 37.08), ('một', 37.26), ('giây', 37.54), ('do', 37.62), ('dự', 37.9), ('nào', 37.9)],
    [('Bởi', 39.02), ('vì', 39.38), ('là', 39.54), ('yeah', 39.74), ('girl', 39.74), ('em', 40.28), ('vẫn', 40.44), ('luôn', 40.6), ('làm', 40.76), ('cho', 40.96), ('anh', 40.96), ('tự', 41.24), ('hào', 41.58)],
    [('Anh', 41.92), ('ghét', 42.52), ('nhất', 42.68), ('mỗi', 42.88), ('lần', 43.02), ('đi', 43.16), ('phỏng', 43.38), ('vấn', 43.6)],
    [('Họ', 43.74), ('lại', 43.94), ('hỏi', 44.04), ('câu', 44.24), ('hỏi', 44.44), ('đó', 44.58), ('mà', 44.7), ('xem', 44.88)],
    [('Họ', 45.46), ('hỏi', 46.0), ('anh', 46.14), ('về', 46.36), ('hình', 46.48), ('mẫu', 46.68), ('lý', 46.94), ('tưởng', 47.04)],
    [('Nhưng', 47.18), ('không', 47.32), ('thể', 47.56), ('trả', 47.74), ('lời', 47.88), ('đó', 48.08), ('là', 48.18), ('em', 48.4)],
]
ENDS = [1.66, 2.62, 4.24, 5.1, 6.16, 7.89, 9.46, 11.38, 12.96, 14.68, 16.62, 18.14, 20.22, 22.16, 22.88, 24.4, 25.96, 28.1, 29.86, 31.66, 33.3, 35.62, 38.4, 41.92, 43.74, 45.46, 47.18, 48.72]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    if SIGN:
        signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Có 1000 lý do để phải ghen   [splash: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='splash', palette='hong')
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.3, breathe, palette='hong')
    gradient_fade_out('' + text(LINES[0]), 0.25, palette='hong')

    # Nhưng em không   [bounce: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='bounce', palette='hong', indent=4)
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, breathe, palette='hong', indent=4)
    newline()

    # Em up hình biết chắc anh phải xem   [typo: bạn chọn]
    sync_words(song, LINES[2], ENDS[2], mode='typo', palette='tim')
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.1, shine, palette='tim')
    newline()

    # Và đặc biệt phải khen   [sparkle: bạn chọn]
    sync_words(song, LINES[3], ENDS[3], mode='sparkle', palette='tim', indent=4)
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.1, breathe, palette='tim', indent=4)
    newline()

    # Sau mỗi lần xem xong   [jump: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='jump', palette='bien', indent=8)
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.3, breathe, palette='bien', indent=8)
    dissolve_out('        ' + text(LINES[4]), 0.25, palette='bien')

    # Anh luôn muốn cài cho em thêm cúc   [words: bạn chọn]
    sync_words(song, LINES[5], ENDS[5], mode='words', palette='bien')
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.1, breathe, palette='bien')
    newline()

    # Khi có thằng con trai nào đi qua   [slide: bạn chọn]
    sync_words(song, LINES[6], ENDS[6], mode='slide', palette='hoanghon')
    hold(song, text(LINES[6]), LINES[7][0][1] - 0.1, shine, palette='hoanghon')
    newline()

    # Vì em và anh luôn muốn chuyện mình nghiêm túc   [words: bạn chọn]
    sync_words(song, LINES[7], ENDS[7], mode='words', palette='hoanghon')
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.1, breathe, palette='hoanghon')
    newline()

    # Không phải just a game như fifa   [glitch: bạn chọn]
    sync_words(song, LINES[8], ENDS[8], mode='glitch', palette='bac', indent=4)
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.1, shine, palette='bac', indent=4)
    newline()

    # Em làm cho mọi bài nhạc chia tay   [typewriter: bạn chọn]
    sync_words(song, LINES[9], ENDS[9], mode='typewriter', palette='bac')
    hold(song, text(LINES[9]), LINES[10][0][1] - 0.3, breathe, palette='bac')
    dissolve_out('' + text(LINES[9]), 0.25, palette='bac')

    # Mà anh đã từng viết nó trở nên vô nghĩa   [words: bạn chọn]
    sync_words(song, LINES[10], ENDS[10], mode='words', palette='vang')
    hold(song, text(LINES[10]), LINES[11][0][1] - 0.1, shine, palette='vang')
    newline()

    # Hai bờ môi chạm nhau vào khuya nay   [hearts: bạn chọn]
    sync_words(song, LINES[11], ENDS[11], mode='hearts', palette='vang')
    hold(song, text(LINES[11]), LINES[12][0][1] - 0.3, breathe, palette='vang')
    sweep_out('' + text(LINES[11]), 0.25, palette='vang')

    # Mình ăn cho thật bốc nên chẳng cần tô nĩa   [shake: bạn chọn]
    sync_words(song, LINES[12], ENDS[12], mode='shake', palette='ngoc')
    hold(song, text(LINES[12]), LINES[13][0][1] - 0.1, shine, palette='ngoc')
    newline()

    newline()  # hết đoạn

    # Em luôn tự tin   [spotlight: bạn chọn]
    sync_words(song, LINES[13], ENDS[13], mode='spotlight', palette='hong')
    hold(song, text(LINES[13]), LINES[14][0][1] - 0.3, breathe, palette='hong')
    drift_out('' + text(LINES[13]), 0.25, palette='hong')

    # thu hút   [bloom: bạn chọn]
    sync_words(song, LINES[14], ENDS[14], mode='bloom', palette='tim', indent=4)
    hold(song, text(LINES[14]), LINES[15][0][1] - 0.3, breathe, palette='tim', indent=4)
    gradient_fade_out('    ' + text(LINES[14]), 0.25, palette='tim')

    # Điểm số luôn nằm ở top đầu   [rise: bạn chọn]
    sync_words(song, LINES[15], ENDS[15], mode='rise', palette='tim')
    hold(song, text(LINES[15]), LINES[16][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Lần đầu gặp thì anh đã nhìn thấu   [letters: bạn chọn]
    sync_words(song, LINES[16], ENDS[16], mode='letters', palette='bien', indent=4)
    hold(song, text(LINES[16]), LINES[17][0][1] - 0.3, breathe, palette='bien', indent=4)
    dissolve_out('    ' + text(LINES[16]), 0.25, palette='bien')

    # Và cũng chẳng cần giấu là hai ta khớp màu   [rainbow: bạn chọn]
    sync_words(song, LINES[17], ENDS[17], mode='rainbow', palette='bien')
    hold(song, text(LINES[17]), LINES[18][0][1] - 0.1, breathe, palette='bien')
    newline()

    # Em vẫn hay còn giận anh khi mà xem qua   [glide: bạn chọn]
    sync_words(song, LINES[18], ENDS[18], mode='glide', palette='hoanghon')
    hold(song, text(LINES[18]), LINES[19][0][1] - 0.1, shine, palette='hoanghon')
    newline()

    # Về những gì mà anh nói ở trên camera   [splash: bạn chọn]
    sync_words(song, LINES[19], ENDS[19], mode='splash', palette='hoanghon', indent=4)
    hold(song, text(LINES[19]), LINES[20][0][1] - 0.1, breathe, palette='hoanghon', indent=4)
    newline()

    # Hứa với em anh có thể đảm bảo   [words: bạn chọn]
    sync_words(song, LINES[20], ENDS[20], mode='words', palette='bac')
    hold(song, text(LINES[20]), LINES[21][0][1] - 0.1, shine, palette='bac')
    newline()

    # Tất cả thứ có thể ghen đều trên camera   [flicker: bạn chọn]
    sync_words(song, LINES[21], ENDS[21], mode='flicker', palette='bac')
    hold(song, text(LINES[21]), LINES[22][0][1] - 0.1, breathe, palette='bac')
    newline()

    # Bên nhau ta còn không một giây do dự nào   [hearts: bạn chọn]
    sync_words(song, LINES[22], ENDS[22], mode='hearts', palette='vang')
    hold(song, text(LINES[22]), LINES[23][0][1] - 0.1, shine, palette='vang')
    newline()

    # Bởi vì là yeah girl em vẫn luôn làm cho anh tự hào   [showtime: bạn chọn]
    sync_words(song, LINES[23][0:7], LINES[23][7][1] - 0.05, mode='showtime', palette='vang')
    newline()
    sync_words(song, LINES[23][7:13], ENDS[23], mode='showtime', palette='vang', indent=8)
    hold(song, text(LINES[23][7:]), LINES[24][0][1] - 0.1, breathe, palette='vang', indent=8)
    newline()

    # Anh ghét nhất mỗi lần đi phỏng vấn   [typewriter: bạn chọn]
    sync_words(song, LINES[24], ENDS[24], mode='typewriter', palette='ngoc')
    hold(song, text(LINES[24]), LINES[25][0][1] - 0.1, shine, palette='ngoc')
    newline()

    # Họ lại hỏi câu hỏi đó mà xem   [typo: bạn chọn]
    sync_words(song, LINES[25], ENDS[25], mode='typo', palette='ngoc', indent=4)
    hold(song, text(LINES[25]), LINES[26][0][1] - 0.1, breathe, palette='ngoc', indent=4)
    newline()

    # Họ hỏi anh về hình mẫu lý tưởng   [spotlight: bạn chọn]
    sync_words(song, LINES[26], ENDS[26], mode='spotlight', palette='hong')
    hold(song, text(LINES[26]), LINES[27][0][1] - 0.1, shine, palette='hong')
    newline()

    # Nhưng không thể trả lời đó là em   [bloom: bạn chọn]
    sync_words(song, LINES[27], ENDS[27], mode='bloom', palette='hong', indent=4)
    trailing_dots(song, text(LINES[27]), ENDS[27] + 3.0, palette='hong', indent=4)
    hold(song, with_dots(text(LINES[27])), ENDS[27] + 4.5, heartbeat, palette='hong', indent=4)
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
