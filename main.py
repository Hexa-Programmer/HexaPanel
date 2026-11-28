import curses
from system_information import cpu_percentage
from collections import deque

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
    cpu_graph_width = width // 2 - 5
    cpu_graph_height = height // 2 - 4
    cpu_history = deque([0] * cpu_graph_width, maxlen=cpu_graph_width)
    cpu_graph_top = 4
    cpu_graph_bottom = height // 2 - 2
    cpu_graph_height = cpu_graph_bottom - cpu_graph_top + 1
    cpu_graph_left = 2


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
        cpu_history.append(cpu)
        panel1.addstr(2, 2, f"CPU Usage: {cpu}%     ")
        for col, value in enumerate(cpu_history):
            x = cpu_graph_left + col
            bar_height = int((value / 100) * cpu_graph_height)
            for row_offset in range(cpu_graph_height):
                y = cpu_graph_bottom - row_offset
                if row_offset < bar_height:
                    panel1.addstr(y, x, "█")
                else:
                    panel1.addstr(y, x, " ")
        panel1.refresh() 




        key = panel1.getch()
        if key == ord('Q'):
            break
        curses.napms(500)

curses.wrapper(main)