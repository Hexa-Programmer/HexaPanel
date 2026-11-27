import curses

def main(stdscr):
    stdscr.clear()
    stdscr.addstr(2,5, "HexaPanel")
    text = "Press Shift + Q to quit"
    height, width = stdscr.getmaxyx()
    stdscr.addstr(2, width - len(text) - 5, text)
    title = "System Dashboard"
    line_length = width - len(title)
    left = line_length//2
    right = line_length-left
    stdscr.addstr(4, 0, "═" * left + title + "═" * right)
    while True:
        key = stdscr.getch()
        if key == ord('Q'):
            break
    stdscr.refresh()

curses.wrapper(main)