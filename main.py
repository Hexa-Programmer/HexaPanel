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
    stdscr.box()
    stdscr.refresh()

    # CPU Panel
    panel1 = curses.newwin(height // 2, width // 2 - 1, 6, 1)
    panel1.box()
    panel1.addstr(1, 2, "Panel 1")
    panel1.refresh()

    #GPU Panel
    panel2 = curses.newwin(height // 2, width // 2 - 1, 6, width//2+1)
    panel2.box()
    panel2.addstr(1, 2, "Panel 2")
    panel2.refresh()

    # Other Info Panel
    panel3 = curses.newwin(height // 2 - 6 , width - 2, height // 2 + 6, 1)
    panel3.box()
    panel3.addstr(1, 2, "Panel 2")
    panel3.refresh()

    while True:
        key = panel1.getch()
        if key == ord('Q'):
            break

curses.wrapper(main)