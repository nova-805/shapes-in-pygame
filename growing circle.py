import pygame
pygame.init()
screen=pygame.display.set_mode((600,600))
screen.fill((255,255,255))
blue=(0,0,255)
yellow=(235, 232, 52)
cyan=(74, 181, 177)
purple=(161, 74, 181)
lime=(223, 250, 147)
pygame.display.update()
class Circle():
  def __init__(self,color,pos,radius,width):
    self.circle_color = color
    self.circle_radius = radius
    self.circle_pos = pos
    self.circle_width = width
    self.circle_surface =screen 
  def draw(self):
    self.Draw_Circle=pygame.draw.circle(self.circle_surface, self.circle_color, self.circle_pos, self.circle_radius,self.circle_width)

  def grow (self, r):
    self.circle_radius = self.circle_radius+r
    self.Draw_Circle= pygame.draw.circle(self.circle_surface, self.circle_color, self.circle_pos, self.circle_radius, self.circle_width)
#Making a circle object
blue_circle=Circle(blue, (300,300), 25,0)
yellow_circle=Circle(yellow,(300,300),20,0)
cyan_circle=Circle (cyan,(300,300),15,0)
purple_circle=Circle(purple,(300,300),10,0)
while 1:
   for event in pygame.event.get():
     if event.type == pygame. MOUSEBUTTONDOWN:
       screen.fill((255,255,255))
       blue_circle.draw()
       yellow_circle.draw()
       cyan_circle.draw()
       purple_circle.draw()
       pygame.display.update()
     elif event.type == pygame. MOUSEBUTTONUP:
        screen.fill((255,255,255))
        blue_circle.grow (20)
        yellow_circle.grow (20)
        cyan_circle.grow (20)
        purple_circle.grow (20)
        pygame.display.update()
     elif event.type==pygame.MOUSEMOTION:
       pos=pygame.mouse.get_pos()
       limecircle=Circle(lime,pos,5,1)
       limecircle.draw()
       pygame.display.update()
