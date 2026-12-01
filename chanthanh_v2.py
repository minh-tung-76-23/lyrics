import os
from animation_plus import *

# Chỉnh lệch toàn bài: chữ ra SỚM hơn nhạc -> tăng OFFSET (vd 0.2), TRỄ -> giảm
OFFSET = 0.0
# True = chữ màu, False = chữ trắng
COLOR = False
set_color(COLOR)
# True = tô vàng tên riêng (từ viết hoa giữa câu)
ACCENT = False
set_accent(ACCENT)

# Phát nhạc từ giây thứ START của bài
START = 0.0

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7404492521289665800.mp3'), offset=OFFSET)

LINES = [
    [('Liệu', 0.0), ('người', 0.74), ('ấy', 0.94), ('có', 1.26)],
    [('Yêu', 1.6), ('em', 1.96), ('chân', 2.9), ('thành?', 3.94)],
    [('Nếu', 4.46), ('khóc', 5.2), ('cứ', 5.52), ('chạy', 5.86), ('lại', 6.6), ('với', 7.2), ('anh', 7.84)],
    [('Gom', 8.56), ('hết', 9.28), ('nỗi', 9.58), ('đau', 9.94), ('này', 10.1), ('lên', 10.3), ('bờ', 10.46), ('vai', 10.64)],
    [('để', 10.86), ('chữa', 11.86), ('lành', 12.34)],
    [('Chân', 13.14), ('thành', 13.56), ('đổi', 13.88), ('lại', 14.26), ('gì', 14.54), ('đâu', 14.94)],
    [('Chỉ', 15.62), ('toàn', 16.2), ('phải', 16.62)],
    [('Chứng', 16.82), ('kiến', 17.26), ('thấy', 17.56)],
    [('em', 17.9), ('đau', 18.46)],
    [('anh', 18.78), ('đau', 19.38)],
    [('ta', 20.12), ('đau', 20.42)],
    [('Sao', 20.76), ('cứ', 21.14), ('phải', 21.5)],
    [('xa', 21.82), ('nhau', 22.34)],
    [('xa', 22.74), ('nhau?', 23.34)],
    [('Anh', 24.22), ('cứ', 25.2), ('hy', 25.54), ('vọng', 25.9)],
    [('Rồi', 26.22), ('ôm', 26.42), ('về', 26.42), ('mình', 26.58), ('mớ', 26.86), ('thất', 27.92), ('vọng', 28.42)],
    [('Những', 29.58), ('gì', 30.06), ('đã', 30.22), ('từng', 30.42), ('hứa', 30.6), ('giờ', 30.83), ('đây', 30.92)],
    [('cũng', 31.18), ('chỉ', 31.54), ('là', 31.92), ('lời', 32.32), ('bông', 32.7), ('đùa', 33.46)],
]
ENDS = [1.6, 4.7, 8.56, 10.86, 13.14, 15.62, 16.82, 17.9, 18.78, 19.86, 20.76, 21.82, 22.74, 24.22, 26.22, 29.58, 31.18, 33.76]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    # signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Liệu người ấy có   [words: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='words', palette='tim')
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Yêu em chân thành?   [words: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='words', palette='tim', indent=4)
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, breathe, palette='tim', indent=4)
    newline()

    # Nếu khóc cứ chạy lại với anh   [words: bạn chọn]
    sync_words(song, LINES[2], ENDS[2], mode='words', palette='tim')
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Gom hết nỗi đau này lên bờ vai   [letters: bạn chọn]
    sync_words(song, LINES[3], ENDS[3], mode='letters', palette='tim')
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.1, breathe, palette='tim')
    newline()

    # để chữa lành   [fadein: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='fadein', palette='tim', indent=8)
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.1, breathe, palette='tim', indent=8)
    newline()

    # Chân thành đổi lại gì đâu   [words: bạn chọn]
    sync_words(song, LINES[5], ENDS[5], mode='words', palette='tim')
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Chỉ toàn phải   [reveal: bạn chọn]
    sync_words(song, LINES[6], ENDS[6], mode='reveal', palette='tim')
    hold(song, text(LINES[6]), LINES[7][0][1] - 0.3, breathe, palette='tim')
    gradient_fade_out('' + text(LINES[6]), 0.25, palette='tim')

    # Chứng kiến thấy   [words: bạn chọn]
    sync_words(song, LINES[7], ENDS[7], mode='words', palette='tim', indent=4)
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.1, breathe, palette='tim', indent=4)
    newline()

    # em đau   [drop: bạn chọn]
    sync_words(song, LINES[8], ENDS[8], mode='drop', palette='tim', indent=8)
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.3, breathe, palette='tim', indent=8)
    drift_out('        ' + text(LINES[8]), 0.25, palette='tim')

    # anh đau   [drop: bạn chọn]
    sync_words(song, LINES[9], ENDS[9], mode='drop', palette='tim', indent=8)
    hold(song, text(LINES[9]), LINES[10][0][1] - 0.3, breathe, palette='tim', indent=8)
    dissolve_out('        ' + text(LINES[9]), 0.25, palette='tim')

    # ta đau   [drop: bạn chọn]
    sync_words(song, LINES[10], ENDS[10], mode='drop', palette='tim', indent=8)
    hold(song, text(LINES[10]), LINES[11][0][1] - 0.1, breathe, palette='tim', indent=8)
    newline()

    # Sao cứ phải   [reveal: bạn chọn]
    sync_words(song, LINES[11], ENDS[11], mode='reveal', palette='tim')
    hold(song, text(LINES[11]), LINES[12][0][1] - 0.3, breathe, palette='tim')
    sweep_out('' + text(LINES[11]), 0.25, palette='tim')

    # xa nhau   [fadein: bạn chọn]
    sync_words(song, LINES[12], ENDS[12], mode='fadein', palette='tim', indent=4)
    hold(song, text(LINES[12]), LINES[13][0][1] - 0.3, breathe, palette='tim', indent=4)
    drift_out('    ' + text(LINES[12]), 0.25, palette='tim')

    # xa nhau?   [mist: bạn chọn]
    sync_words(song, LINES[13], ENDS[13], mode='mist', palette='tim', indent=4)
    hold(song, text(LINES[13]), LINES[14][0][1] - 0.1, breathe, palette='tim', indent=4)
    newline()

    # Anh cứ hy vọng   [words: bạn chọn]
    sync_words(song, LINES[14], ENDS[14], mode='words', palette='tim', indent=4)
    hold(song, text(LINES[14]), LINES[15][0][1] - 0.1, breathe, palette='tim', indent=4)
    newline()

    # Rồi ôm về mình mớ thất vọng   [karaoke: bạn chọn]
    sync_words(song, LINES[15], ENDS[15], mode='karaoke', palette='tim')
    hold(song, text(LINES[15]), LINES[16][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Những gì đã từng hứa giờ đây   [letters: bạn chọn]
    sync_words(song, LINES[16], ENDS[16], mode='letters', palette='tim')
    hold(song, text(LINES[16]), LINES[17][0][1] - 0.1, breathe, palette='tim')
    newline()

    # cũng chỉ là lời bông đùa   [mist: bạn chọn]
    sync_words(song, LINES[17], ENDS[17], mode='mist', palette='tim', indent=4)
    trailing_dots(song, text(LINES[17]), ENDS[17] + 3.0, palette='tim', indent=4)
    hold(song, text(LINES[17]) + '...', ENDS[17] + 4.5, breathe, palette='tim', indent=4)
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
