import pygame
W = 650
H = 650
screen = pygame.display.set_mode((650,650))
screen.fill("yellow")
blue = (0,0,255)
pygame.display.update()


class Circle:
    def __init__(self,color,pos,radius,width):
        self.color = color
        self.pos = pos
        self.radius = radius
        self.width = width
        self.circle_surface = screen 
    
    def draw(self):
            self.draw_circle = pygame.draw.circle(self.circle_surface,
                                                          self.color,
                                                          self.pos,
                                                          self.radius,
                                                          self.width)
circle_blue = Circle(blue,(325,325),20,10)

class Rect:
    def __init__(self,color,rect):
        self.color = color
        self.rect = rect
        self.rect_surface = screen

    def draw(self):
        self.draw_rectangle = pygame.draw.rect(self.rect_surface,
                                                self.color,
                                                self.rect
                                                )
rect_blue = Rect(blue,(50,20,30,50))


class Line:
    def __init__(self, color,start_pos,end_pos,width):
        self.color = color
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.width = width
        self.line_surface = screen


    def draw(self):
         self.draw_line = pygame.draw.line(self.line_surface,
                                           self.color,
                                           self.start_pos,
                                           self.end_pos,
                                           self.width)

line_blue = Line(blue,(50,100),(150, 100), 5)



running = True
while running:
    for event in pygame.event.get():
        pygame.display.update()
        if event.type == pygame.QUIT:
            running = False
            break
                    
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_c:
            circle_blue.draw()
            pygame.display.update()
        
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    rect_blue.draw()
                    pygame.display.update()
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_l:
            line_blue.draw()
            pygame.display.update()
             