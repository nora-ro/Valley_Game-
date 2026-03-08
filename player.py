import pygame 
from settings import*
from support import *
from timer import Timer
  
class Player(pygame.sprite.Sprite):
    def __init__(self,pos,group,collision_spries):
        super().__init__(group)
        self.import_assets()
        self.statue='down_idle'
        self.frame_index=0
        
        #general setup

        self.image=self.animation[self.statue][self.frame_index]
        self.rect=self.image.get_rect(center=pos) 
      
        self.z=LAYERS['main']
        #movements
        self.direction=pygame.math.Vector2()  
        self.pos= pygame.math.Vector2(self.rect.center)
        self.speed=200 
        #collision
        self.hitbox=self.rect.copy().inflate((-126,-70)) 
        self.collision_sprites=collision_spries
        
        #timers
        self.timers={
            'tool use':Timer(350,self.use_tool), # use_tool it's a function that executed after timer run out
            'tool switch':Timer(200),
            'seed use':Timer(300,self.use_seed), 
            'seed switch':Timer(200)
        }

        #tools
        self.tools=['hoe','axe','water']
        self.tool_index=0
        self.selected_tool=self.tools[self.tool_index]
        #seeds
        self.seeds=['corn','tomato']
        self.seed_index=0
        self.selected_seed=self.seeds[self.seed_index]

    def use_tool(self):
        pass
    def use_seed(self):
        pass    

    def import_assets(self):
        self.animation ={ 'up':[],'down':[],'left':[],'right':[],
                         'right_idle':[],'left_idle':[],'up_idle':[],'down_idle':[],
                         'up_hoe':[],'down_hoe':[],'left_hoe':[],'right_hoe':[],
                         'up_axe':[],'down_axe':[],'left_axe':[],'right_axe':[],
                         'up_water':[],'down_water':[],'left_water':[],'right_water':[]}
        for animation in self.animation.keys():
            ful_path='graphics/character/'+ animation
            self.animation[animation]=import_folder(ful_path) 
            
    
    def animate(self,dt):
        self.frame_index += 4*dt
        if self.frame_index >=len(self.animation[self.statue]):
            self.frame_index=0
        self.image=self.animation[self.statue][int(self.frame_index)]    
               
    def input(self):
        keys=pygame.key.get_pressed()

        if not self.timers['tool use'].active:
            if keys[pygame.K_UP]:
               self.direction.y=-1
               self.statue='up'
            elif keys[pygame.K_DOWN]:
                self.direction.y=1 
                self.statue='down' 
            else:
               self.direction.y=0
            if keys[pygame.K_RIGHT]:
               self.direction.x=1
               self.statue='right'

            elif keys[pygame.K_LEFT]:
                self.direction.x=-1 
                self.statue='left'
            else:
                self.direction.x=0 
        
        #toool use
            if keys[pygame.K_SPACE]:
               self.timers['tool use'].activate() 
               self.direction=pygame.math.Vector2()
               self.frame_index=0
            #change tool
            if keys[pygame.K_q] and not self.timers['tool switch'].active: # the selected tool is axe 
                self.timers['tool switch'].activate()
                self.tool_index +=1  #(the second element in the list)
                self.tool_index=self.tool_index if self.tool_index<len(self.tools) else 0
                self.selected_tool=self.tools[self.tool_index]
         # seed use
            if keys[pygame.K_LCTRL]:
               self.timers['seed use'].activate() 
               self.direction=pygame.math.Vector2()
               self.frame_index=0 
               print('use seed')   

         #change seed
            if keys[pygame.K_w] and not self.timers['tool switch'].active: # the selected seed is corn
                self.timers['seed switch'].activate()
                self.seed_index +=1  #(the second element in the list)
                self.seed_index=self.seed_index if self.seed_index<len(self.seeds) else 0
                self.selected_seed=self.seeds[self.seed_index] 

    def get_statue(self):
         #idle
        if self.direction.magnitude()==0:
           self.statue=self.statue.split('_')[0]+'_idle' 
        #tool use
        if self.timers['tool use'].active:
            self.statue=self.statue.split('_')[0]+'_'+self.selected_tool 
    def update_timer(self):
        for timer in self.timers.values():
            timer.update()
      
    def collision(self,direction):
        for sprite in self.collision_sprites.sprite():
            if hasattr(sprite,'hitbox'):
                if sprite.hitbox.colliderect(self.hitbox):
                   pass   

    def move(self,dt):
        #normalizing a vector
        if self.direction.magnitude()>0:
           self.direction=self.direction.normalize()

        #horizontal movement   
        self.pos.x +=self.direction.x * self.speed*dt
        self.hitbox.centerx=round(self.pos.x)
        self.rect.centerx=self.hitbox.centerx
        #vertical movement
        self.pos.y +=self.direction.y * self.speed*dt
        self.hitbox.centerx=round(self.pos.y)
        self.rect.centery=self.pos.y 

    def update(self,dt):
        self.input()
        self.get_statue() 
        self.update_timer()  
        self.move(dt)
        self.animate(dt)     

