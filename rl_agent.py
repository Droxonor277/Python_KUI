
import numpy as np
import time
import random

DISCOUNT_FACTOR = 0.751 
ALPHA = 0.6 
EPSILON = 0.2 

def Epsilon_greedy_action_selection(EPSILON, state,q_table,env):
    
    """
    Vybrání akce v pomocí algoritmu greedy-epsilon, kde se vyhledává 
    nejlepší akce pro daný krok s nízkou možností náhodného vybrání 
    kroku pro zlepšení chodu algoritmu
    
    Return akci pro dané pole
    """

    # náhodná float hodnota od 0 do 1 pro možnost náhodného výběru a 
    # zlepšení chodu algoritmu
    rand = random.uniform(0, 1) 
    action = 0 # pomocná proměná pro uložení vybrané akce

    if rand < EPSILON:
        action = env.action_space.sample() # výběr náhodné akce
    else:
        action = np.argmax(q_table[state[0],state[1],:])

    return action

def learn_policy(env):

    """
    Q-learning algorithm

    Return policy environment
    """

    # start timer
    t = time.process_time()

    # Maze size
    x_dims = env.observation_space.spaces[0].n
    y_dims = env.observation_space.spaces[1].n
    maze_size = tuple((x_dims, y_dims))

    # Number of discrete actions
    num_actions = env.action_space.n

    # Q-table:
    q_table = np.zeros([maze_size[0], maze_size[1], num_actions], dtype=float)
    policy =  dict() 

    while True:
        obv = env.reset() # reset enviromentu
        state = obv[0:2] # inicializování znovu počátečního stavu
        is_done = False # reset kontrolní proměné, jestli algoritmus našel cíl         

        # průběh jedné iterace
        while is_done != True:

            action = Epsilon_greedy_action_selection(EPSILON, state,q_table,env)

            # průzkum oblasti, kam jsme se dostali pomocí náhodného výběru
            # akcí
            curent_state, reward, is_done, _ = env.step(action) 

            # inicializace dalšího stavu do kterého jsme se dostali
            next_state = curent_state[0:2]

            # Výpočet phodnoty pro daný stav
            old_value = (1 - ALPHA) * q_table[state[0],state[1],action]
            best_next_value = reward + DISCOUNT_FACTOR * np.max(q_table[next_state[0],next_state[1],:])
            new_value = old_value + ALPHA * best_next_value
            q_table[state[0],state[1],action] = new_value 
                        
            # time kill kvůli splnění  
            if (time.process_time() - t) > 19:
                break

            state = next_state # přechod na nový stav

        # time kill kvůli splnění 
        if (time.process_time() - t) > 19:
            break


    # nalezení nejlepší policy pro dané pole
    for i in range(x_dims): # prohledávání řádků
        for j in range(y_dims): # prohledávání sloupců
            policy[(i,j)] = np.argmax(q_table[i,j,:])
    
    return policy
