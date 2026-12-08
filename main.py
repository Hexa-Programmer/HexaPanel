import curses
from system_information import cpu_percentage, memory_percentage, memory_available, memory_used, processor, host_model, disk_free, disk_percentage, disk_total, disk_used
from collections import deque

def main(stdscr):
    stdscr.clear()
    cpu = cpu_percentage()
    stdscr.addstr(2,2, "HexaPanel")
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


    #Memory Panel
    panel2 = curses.newwin(height // 2, width // 2 - 1, 6, width//2+1)
    panel2.box()
    panel2.addstr(1, 2, "Memory Usage")
    memory_graph_width = width // 2 - 5
    memory_graph_height = height // 2 - 4
    memory_history = deque([0] * memory_graph_width, maxlen=memory_graph_width)
    memory_graph_top = 4
    memory_graph_bottom = height // 2 - 2
    memory_graph_height = cpu_graph_bottom - cpu_graph_top + 1
    memory_graph_left = 2
    panel2.refresh()

    # SSD Info
    dp = disk_percentage()
    du = int(disk_used())
    dt = int(disk_total())
    df = int(disk_free())
    panel3 = curses.newwin(height // 2 - 6 , (width//3)*2 - 2, height // 2 + 6, 1)
    panel3.box()
    panel3.addstr(1, 2, "Drive Information")
    panel3.addstr(2, 2, f"{dp} % Used")
    panel3.addstr(3, 2, f"{du}GB  /  {dt}GB Used")
    panel3.addstr(4, 2, f"Free Space: {df}")
    panel3.refresh()


    # Other Info Panel
    host = host_model()
    proc = processor()
    panel4 = curses.newwin(height // 2 - 6 , width//3 - 2, height // 2 + 6, (width//3)*2)
    panel4.box()
    panel4.addstr(1, 2, "System Information")
    panel4.addstr(2, 2, f"Model: {host}")
    panel4.addstr(3, 2, f"Processor: {proc}")
    panel4.refresh()

    panel1.nodelay(True)
    panel2.nodelay(True)
    while True:
        panel_width = width // 2 - 1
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

        memory = memory_percentage()
        memory_history.append(memory)
        panel2.addstr(2, 2, f"RAM: {memory:.2f}%     ")
        mu = memory_used()
        ma = memory_available()
        ram_text = f"{mu:.2f} / {ma:.2f} GB"
        panel2.addstr(2, panel_width - len(ram_text) - 2, ram_text)

        for col, value in enumerate(memory_history):
            x = memory_graph_left + col
            bar_height = int((value / 100) * memory_graph_height)
            for row_offset in range(memory_graph_height):
                y = memory_graph_bottom - row_offset
                if row_offset < bar_height:
                    panel2.addstr(y, x, "█")
                else:
                    panel2.addstr(y, x, " ")
        panel2.refresh() 


        key = panel1.getch()
        if key == ord('Q'):
            break
        curses.napms(500)

import sys

VERSION = "0.1.0"

if __name__ == "__main__":
    if "--version" in sys.argv:
        print(f"hexapanel {VERSION}")
        raise SystemExit(0)
    curses.wrapper(main)
