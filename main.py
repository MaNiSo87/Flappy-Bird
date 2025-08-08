import pygame
from sys import exit
import config
import components
import player
import brain

pygame.init()
clock = pygame.time.Clock()
player_obj = player.Player()
brain_obj = brain.Brain()

def generate_pipes():
    config.pipes.append(components.Pipes(config.wid_width))

def quit_game():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

def reset_game():
    global player_obj
    player_obj = player.Player()
    config.pipes.clear()
    generate_pipes()
    

def main():
    i = 0
    gen = 1
    reward = 0
    pipes_spawn_time = 10
    pipes_passed = 0  # Track number of pipes passed
    pipe_data = (0, 100, 100)  # Default relative distances: top gap, bottom gap, x distance
    while True:
        quit_game()

        config.window.fill((0, 0, 0))
        config.ground.draw(config.window)

        if pipes_spawn_time <= 0:
            generate_pipes()
            pipes_spawn_time = 240
        pipes_spawn_time -= 1
        

        first_pipe = True
        for p in config.pipes:
            if first_pipe and p.x-69 >= 0:
                
                vertical_distance_to_top_pipe = (player_obj.y) - p.top_height
                vertical_distance_to_bottom_pipe = (500-p.bottom_height) - (player_obj.y+20) 
                
                horizontal_distance_to_pipe = abs((p.x+8) - (player_obj.x+10))
                pipe_data = (vertical_distance_to_top_pipe, vertical_distance_to_bottom_pipe, horizontal_distance_to_pipe)
                first_pipe = False

            p.draw(config.window)
            reward = p.update(reward)
            # Count pipes passed
            if p.passed:
                pipes_passed += 1
            if p.off_screen:
                config.pipes.remove(p)

        player_obj.update_live_players(i, pipe_data, brain_obj)
        
        if not player_obj.alive:
            print(f'{gen} | {i} | Reward: {reward}')
            with open("note1.txt", "a") as file:
                file.write(str(f'{gen} | {i} | Reward: {reward}'))
                file.write('\n')
            brain_obj.result.append(reward)

            if i == 19:
                brain_obj.update_gen()
                i = -1
                gen += 1
            
            pygame.display.flip()
            pygame.time.wait(500)
            reset_game()

            pipes_spawn_time = 240
            reward = 0
            pipes_passed = 0 
            i += 1
            continue

        clock.tick(60)
        pygame.display.flip()
        

if __name__ == "__main__":
    main()