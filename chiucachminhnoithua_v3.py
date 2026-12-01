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

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7511689475299282194.mp3'), offset=OFFSET)

LINES = [
    [('Giá', 0.0), ('mà', 0.64), ('em', 1.26), ('cũng', 1.86), ('yêu', 2.18), ('anh', 2.86), ('nhiều', 3.62)],
    [('I', 4.62), ('told', 5.22), ('you', 5.48), ('that', 5.6), ('never', 5.82), ('leave', 6.12), ('me', 6.14), ('alone', 6.14)],
    [('Trái', 6.24), ('tim', 6.4), ('anh', 6.58), ('giờ', 6.7), ('đau', 6.86), ('thế', 7.08)],
    [('Nói', 7.54), ('buông', 8.0), ('nhưng', 8.12), ('mà', 8.36), ('đâu', 8.56), ('dễ', 8.9)],
    [('Không', 9.24), ('còn', 9.44), ('cơ', 9.68), ('hội', 9.86), ('đâu', 10.06), ('bé,', 10.5), ('oh', 11.04), ('yeah', 11.74)],
    [('Baby,', 12.22), ('are', 12.82), ('you', 13.02), ('so', 13.12), ('bad?', 13.6)],
    [('Kết', 13.94), ('cục', 14.14), ('vẫn', 14.4), ('vậy,', 14.54), ('đâu', 14.78), ('khác', 14.98)],
    [('Thêm', 15.44), ('một', 15.7), ('bài', 15.98), ('nhạc', 16.1), ('so', 16.32), ('sad', 16.74)],
    [('how', 17.0), ('I', 17.32), ('feel', 17.5), ('about', 17.7), ('love,', 18.0), ('no', 18.78), ('cap', 19.06)],
    [('Chứng', 19.54), ('kiến', 20.2), ('anh', 20.36), ('ra', 20.48), ('nông', 20.56), ('nỗi', 20.78), ('này', 20.98), ('liệu', 21.32), ('có', 21.54), ('phải', 21.9)],
    [('là', 22.2), ('điều', 22.56), ('em', 22.88), ('muốn', 23.28), ('thấy?', 23.68)],
    [('Oh', 24.82), ('baby,', 25.0), ('no', 25.24), ('no', 25.48), ('no', 25.8)],
    [('Vứt', 26.2), ('hết', 26.48), ('kỷ', 26.72), ('niệm', 26.9), ('đằng', 27.14), ('sau,', 27.3)],
    [('nếu', 27.86), ('như', 28.02), ('ta', 28.24), ('chẳng', 28.34), ('cần', 28.58), ('nhau', 28.84)],
    [('Oh', 29.57), ('bae', 30.03)],
    [('Lần', 30.5), ('này', 31.06), ('thì', 31.32), ('anh', 31.5), ('chịu', 31.68), ('thua', 31.96), ('em', 32.7), ('rồi', 33.22)],
    [('Em', 33.88), ('bỏ', 34.3), ('anh', 34.46), ('đi', 34.6), ('ngay', 34.78), ('giữa', 35.02), ('đêm', 35.98), ('tối', 36.34)],
    [('Từng', 37.4), ('giọt', 37.78), ('nước', 38.06), ('mắt', 38.16), ('anh', 38.28), ('chợt', 38.5), ('tuôn', 38.86)],
    [('Một', 39.24), ('người', 39.52), ('nắm', 39.64), ('một', 39.88), ('người', 40.04), ('buông', 40.22)],
    [('I', 40.74), ('told', 41.0), ('you', 41.3), ('that', 41.46), ('never', 41.62), ('leave', 41.96), ('me', 42.46), ('alone🩶', 42.76)],
]
ENDS = [4.62, 6.24, 7.54, 9.24, 12.22, 13.9, 15.44, 17.0, 19.54, 22.2, 24.46, 26.2, 27.62, 29.1, 30.33, 33.88, 37.4, 39.24, 40.74, 43.3]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    if SIGN:
        signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Giá mà em cũng yêu anh nhiều   [mist: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='mist', palette='hong', indent=4)
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.1, heartbeat, palette='hong', indent=4)
    newline()

    # I told you that never leave me alone   [typewriter: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='typewriter', palette='hong')
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, breathe, palette='hong')
    newline()

    # Trái tim anh giờ đau thế   [fadein: bạn chọn]
    sync_words(song, LINES[2], ENDS[2], mode='fadein', palette='tim')
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.3, breathe, palette='tim')
    dissolve_out('' + text(LINES[2]), 0.25, palette='tim')

    # Nói buông nhưng mà đâu dễ   [words: bạn chọn]
    sync_words(song, LINES[3], ENDS[3], mode='words', palette='tim')
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.3, breathe, palette='tim')
    drift_out('' + text(LINES[3]), 0.25, palette='tim')

    # Không còn cơ hội đâu bé, oh yeah   [letters: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='letters', palette='bien')
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.1, breathe, palette='bien')
    newline()

    # Baby, are you so bad?   [glitch: bạn chọn]
    sync_words(song, LINES[5], ENDS[5], mode='glitch', palette='bien')
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.1, breathe, palette='bien')
    newline()

    # Kết cục vẫn vậy, đâu khác   [reveal: bạn chọn]
    sync_words(song, LINES[6], ENDS[6], mode='reveal', palette='hoanghon')
    hold(song, text(LINES[6]), LINES[7][0][1] - 0.1, shine, palette='hoanghon')
    newline()

    # Thêm một bài nhạc so sad   [flow: bạn chọn]
    sync_words(song, LINES[7], ENDS[7], mode='flow', palette='hoanghon')
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.1, breathe, palette='hoanghon')
    newline()

    # how I feel about love, no cap   [typewriter: bạn chọn]
    sync_words(song, LINES[8], ENDS[8], mode='typewriter', palette='bac')
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.1, shine, palette='bac')
    newline()

    # Chứng kiến anh ra nông nỗi này liệu có phải   [karaoke: bạn chọn]
    sync_words(song, LINES[9], ENDS[9], mode='karaoke', palette='bac')
    hold(song, text(LINES[9]), LINES[10][0][1] - 0.1, breathe, palette='bac')
    newline()

    # là điều em muốn thấy?   [spotlight: bạn chọn]
    sync_words(song, LINES[10], ENDS[10], mode='spotlight', palette='vang', indent=8)
    hold(song, text(LINES[10]), LINES[11][0][1] - 0.1, shine, palette='vang', indent=8)
    newline()

    # Oh baby, no no no   [shake: bạn chọn]
    sync_words(song, LINES[11], ENDS[11], mode='shake', palette='vang', indent=4)
    hold(song, text(LINES[11]), LINES[12][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Vứt hết kỷ niệm đằng sau,   [scramble: bạn chọn]
    sync_words(song, LINES[12], ENDS[12], mode='scramble', palette='ngoc')
    hold(song, text(LINES[12]), LINES[13][0][1] - 0.1, shine, palette='ngoc')
    newline()

    # nếu như ta chẳng cần nhau   [split: bạn chọn]
    sync_words(song, LINES[13], ENDS[13], mode='split', palette='ngoc')
    hold(song, text(LINES[13]), LINES[14][0][1] - 0.1, breathe, palette='ngoc')
    newline()

    # Oh bae   [fadein: bạn chọn]
    sync_words(song, LINES[14], ENDS[14], mode='fadein', palette='hong', indent=8)
    hold(song, text(LINES[14]), LINES[15][0][1] - 0.1, shine, palette='hong', indent=8)
    newline()

    # Lần này thì anh chịu thua em rồi   [karaoke: bạn chọn]
    sync_words(song, LINES[15], ENDS[15], mode='karaoke', palette='hong')
    hold(song, text(LINES[15]), LINES[16][0][1] - 0.1, breathe, palette='hong')
    newline()

    # Em bỏ anh đi ngay giữa đêm tối   [slide: bạn chọn]
    sync_words(song, LINES[16], ENDS[16], mode='slide', palette='tim')
    hold(song, text(LINES[16]), LINES[17][0][1] - 0.1, shine, palette='tim')
    newline()

    # Từng giọt nước mắt anh chợt tuôn   [drop: bạn chọn]
    sync_words(song, LINES[17], ENDS[17], mode='drop', palette='tim')
    hold(song, text(LINES[17]), LINES[18][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Một người nắm một người buông   [spotlight: bạn chọn]
    sync_words(song, LINES[18], ENDS[18], mode='spotlight', palette='bien', indent=4)
    hold(song, text(LINES[18]), LINES[19][0][1] - 0.1, breathe, palette='bien', indent=4)
    newline()

    # I told you that never leave me alone🩶   [typewriter: bạn chọn]
    sync_words(song, LINES[19], ENDS[19], mode='typewriter', palette='bien')
    hold(song, text(LINES[19]), ENDS[19] + 1.5, heartbeat, palette='bien')
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
