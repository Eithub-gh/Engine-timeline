import os, stat, json, time

def compile_data_with_horizontal(data, base):

    with open(data, "r") as data1:

        data2 = json.load(data1)

        filename=data2["Name"]

        del data2["Name"]

    with open(filename, "w") as data1:

        screen = data2["Screen"]["Screen"]

        data_FPS = screen["FPS"]

        del data2["Screen"]

        condition = data2["Condition"]



        data1.write("import sys, pygame\n"
                    "from pygame.locals import *"
                    "\n"
                    "class visual_objects(pygame.sprite.Sprite):\n"
                    "   def __init__(self, list, argument, variables):\n"
                    "       self.x = list[0]\n"
                    "       self.y = list[1]\n"
                    "       self.last_x = list[0]\n"
                    "       self.last_y = list[1]\n"
                    "       if argument == \"rect\"\n:"
                    
                    "           self.color = list[2]\n"
                    
                    "           self.width = list[3]\n"
                    "           self.height = list[4]\n"
                    "           self.image = pygame.Surface((self.width, self.height))\n"
                    "           self.rect = self.image.get_rect()\n"
                    "           self.rect.topleft = (self.x, self.y)\n"
                    
                    "       else:\n"
                    
                    "           self.color = None\n"
                    "           self.width = None\n"
                    "           self.height = None\n"
                    "           self.image = pygame.image.load(list[2]).convert()\n"
                    "           self.rect = self.image.get_rect()\n"
                    "        self.variables = variables"
                    "class player(visual_objects)\n"
                    "   def __init__(self, events):\n"
                    "       self.events = events\n"
                    "    def update(self, "
                    "def physics_update(screen, objects):\n"
                    "   "  
                    f"fixed_FPS = {data_FPS}\n"
                    "dt = 1.0/fixed_FPS"
                    "accumulator = 0.0\n"
                    "clock = pygame.time.clock()\n"
                    "current_time = pygame.time.get_ticks() / 1000.0"
                    "\n"
                    f"data = {data2}"
                    "script = data[\"Objects\"]\n"
                    "\n"
                    "running = True\n"
                    f"condition = {condition}\n"
                    "while running:\n"
                    "   new_time = pygame.time.get_ticks() / 1000.0\n"
                    "   frame_time = new_time - current_time\n"
                    "   current_time = new_time\n"
                    "   if frame_time > 0.25:\n"
                    "       frame_time = 0.25\n"
                    "   accumulator += frame time"
                    "\n"
                    "   for i in pygame.event.get():\n"
                    "       if pygame.event.event_name(i) == condition:\n"
                    "           running = False"
                    "       for key, value in script:\n"
                    "           temp = key[\"function\"]\n"
                    )


