import curses
from system_information import cpu_percentage

def main(stdscr):
    stdscr.clear()
    cpu = cpu_percentage()
    stdscr.addstr(1,1, "HexaPanel")
    text = "Press Shift + Q to quit"
    height, width = stdscr.getmaxyx()
    stdscr.addstr(2, width - len(text) - 5, text)
    title = "System Dashboard"
    line_length = width - len(title)
    left = line_length//2
    right = line_length-left
    stdscr.addstr(5, 0, "═" * left + title + "═" * right)
    stdscr.box()
    stdscr.refresh()

    # CPU Panel
    panel1 = curses.newwin(height // 2, width // 2 - 1, 6, 1)
    panel1.box()
    panel1.addstr(1, 2, "CPU Performance")

    #GPU Panel
    panel2 = curses.newwin(height // 2, width // 2 - 1, 6, width//2+1)
    panel2.box()
    panel2.addstr(1, 2, "Panel 2")
    panel2.refresh()

    # Other Info Panel
    panel3 = curses.newwin(height // 2 - 6 , width - 2, height // 2 + 6, 1)
    panel3.box()
    panel3.addstr(1, 2, "Panel 3")
    panel3.refresh()

    panel1.nodelay(True)
    while True:
        #CPU Info
        cpu = cpu_percentage()
        panel1.addstr(2, 2, f"CPU Usage: {cpu}%     ")
        panel1.refresh()  



        key = panel1.getch()
        if key == ord('Q'):
            break

curses.wrapper(main)