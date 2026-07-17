
from cmath import pi
import kuimaze
import random
import os
import time
import sys

#MAP = 'maps/easy/easy1.bmp'
MAP = 'maps/normal/normal11.bmp'
MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), MAP)
GRAD = (0, 0) # počáteční stav
SKIP = False 
SAVE_EPS = True
VERBOSITY = 0


PROBS = [0.8, 0.1, 0.1, 0] # pravděpodobnosti kudy půjde robot
DISCOUNT_FACTOR = 0.9999
EPSILON = 0.0000001

# vizualizualizuje všechn
def get_visualisation_values(dictvalues):
    if dictvalues is None:
        return None
    ret = []
    for key, value in dictvalues.items():
        #ret.append({'x': key[0], 'y': key[1], 'value': [value, value, value, value]})
        ret.append({'x': key[0], 'y': key[1], 'value': value})
    return ret


def init_utils(problem):
    '''
    Initialize all state utilities to zero except the goal states
    :param problem: problem - object, for us it will be kuimaze.Maze object
    :return: dictionary of utilities, indexed by state coordinates
    '''
    utils = dict()

    
    x_dims = problem.observation_space.spaces[0].n
    y_dims = problem.observation_space.spaces[1].n

    for x in range(x_dims):
        for y in range(y_dims):
            utils[(x,y)] = 0

    for state in problem.get_all_states():
        #print(state.reward)
        utils[(state.x, state.y)] = state.reward # problem.get_state_reward(state)
    
    return utils

# the init functions are provided for your convenience, modify, use ...
def init_policy(problem):
    policy = dict() # udělat slovník

    # Pro jít postupně všechny dosažitelné stavy
    for state in problem.get_all_states():

        # Pokud-li je stat terminálním stavem, tak pokračovat na další člen
        if problem.is_goal_state(state):
            policy[state.x, state.y] = None
            continue

        # vytvořit seznam všech možných akcí  
        actions = [action for action in problem.get_actions(state)]

        # vybrat nějakou akci pro daný stav
        policy[state.x, state.y] = random.choice(actions)

    return policy,actions

# vybrání nejlepší možné policy podle vypočítaných hodnot
def choice_best_policy(utils,problem):

    """
    Vrátí nejlepší možnou policy pro celý prostor, termální stavy budou None
    """
    policy = dict()
    _,actions = init_policy(problem) # zjištění možných akcí

    # zjištění omezení maximálních royměrů pole
    maxstate = (problem.observation_space.spaces[0].n -1 ,problem.observation_space.spaces[1].n -1)

    # procházení celého prostoru
    for state in problem.get_all_states():
        temp_value = []
        move = []
        
        # pokud-li je to termální stav, tak se do slovníku zapíše jako None
        if problem.is_terminal_state(state):
            policy[state.x,state.y] = None
        
        # pokud-li to není stěna, tak se pro něj najdou všechny možné policy
        # a vybere se ta nejlepší
        elif utils[state.x,state.y] != 0:
            for act in actions:                
                
                # rozhodnuti jaky stav se bude prohledavat 
                if act == actions[2]: # pohyb: "\/"
                    new_state = (state.x,state.y +1)
                    
                elif act == actions[1]: # pohyb: ">"
                    new_state = (state.x +1,state.y )
                    
                elif act == actions[3]: # pohyb: '<'
                    new_state = (state.x -1,state.y)

                elif act == actions[0]:   # pohyb: "/\"
                    new_state = (state.x,state.y -1 )


                # Ošetření záporných hodnot a hodnot větších než je veliskost 
                # prostoru pro hlavní směr když je tam zeď tak robot nikam 
                # nepůjde a zůstane v daném poli
                if (new_state[0] < 0 or new_state[1] < 0 or maxstate[1] < new_state[1] or maxstate[0] < new_state[0]):
                    continue 
                
                # ochrana aby vybrané políčko nebyla stěna
                if utils[new_state] == 0.0:
                    continue

                # najde nejlepší možnou policy pro daný state
                temp_value.append(utils[new_state])
                move.append(act)            
                i = temp_value.index(max(temp_value))
                policy[state.x,state.y]= move[i]

    return policy

def find_policy_via_value_iteration(problem,DISCOUNT_FACTOR,EPSILON):
    
    """
    Vrací policy pro daný prostor vzpočítanou metodou value_iteration
    """

    # přiřazení nějaké hodnoty do všech poliček
    utils = init_utils(problem) 
    temp_utils = init_utils(problem) 

    # zjištění maximální elikosti prostoru
    maxstate = (problem.observation_space.spaces[0].n -1 ,problem.observation_space.spaces[1].n -1)
    policy,_ = init_policy(problem) # inixialiyování policy pro yjištění termálních stavů
    t = time.process_time() # začetek výpočtu času pro time kill
    
    new_state = [] # nový stav do kterého chceme jít
    left_new_state = [] # nový stav na levo od stavu do kterého chceme jít
    right_new_state = [] # nový stav na pravo od stavu do kterého chceme jít
    delta = 0 # list všech možných nových existujících delt 
    value = [] 
    ending = False # ukončovací pomocná proměná

    # bude se to iterovat dokud to nespadne pod hledané Epsilon
    while True: #ending == False: 
         
        delta = 0

        # procházeni vsech dosazitelných stavů
        for state in problem.get_all_states():
            
            # resetování hodnoty
            value = []

            # uložení stávající hodnoty stavu 
            temp = utils[(state.x, state.y)]

            # pokud není stav konečnou hodnotou nebo stěnou přiřaď novou hodnotu stavu
            # podle konečných stavů
            if policy[(state.x,state.y)] != None and policy[(state.x,state.y)] != None and utils[(state.x,state.y)] != 0:
                
                # prochazení vsech moznych akci 
                for actions in range(4):

                    # resetovani stavu pro nove prohledavani 
                    new_state = []
                    left_new_state = []
                    right_new_state = []
                    left_wall = False
                    right_wall = False

                    # rozhodnuti jaky stav se bude prohledavat 
                    if actions == 0: # pohyb: "\/"
                        new_state = (state.x,state.y +1)
                        left_new_state = (state.x +1,state.y )
                        right_new_state = (state.x -1,state.y )
                    
                    elif actions == 1: # pohyb: ">"
                        new_state = (state.x +1,state.y )
                        left_new_state = (state.x,state.y -1)
                        right_new_state = (state.x,state.y +1)
                   
                    elif actions == 2: # pohyb: '<'
                        new_state = (state.x -1,state.y)
                        left_new_state = (state.x,state.y +1) 
                        right_new_state = (state.x,state.y -1)
              
                    elif actions == 3:   # pohyb: "/\"
                        new_state = (state.x,state.y -1 )
                        left_new_state = (state.x -1,state.y )
                        right_new_state = (state.x +1,state.y )
      
                    else:
                        print("Wrong!")

                    # Pojištění, že nebude moci robot opustit stanovený prostor

                    # Ošetření záporných hodnot a hodnot větších než je veliskost prostoru pro hlavní směr
                    # když je tam zeď tak robot nikam nepůjde a zůstane v daném poli
                    if (new_state[0] < 0 or new_state[1] < 0 or maxstate[1] < new_state[1] or maxstate[0] < new_state[0]):
                        continue 

                    # Ošetření záporných hodnot a hodnot větších než je veliskost prostoru pro vedlejší směr levo
                    if (left_new_state[0] < 0 or left_new_state[1] < 0 or maxstate[1] < left_new_state[1] or 
                        maxstate[0] < left_new_state[0] or utils[left_new_state] == 0):
                        left_wall = True

                    # Ošetření záporných hodnot a hodnot větších než je veliskost prostoru pro vedlejší směr pravo
                    if (right_new_state[0] < 0 or right_new_state[1] < 0 or maxstate[1] < right_new_state[1] or
                        maxstate[0] < right_new_state[0] or utils[right_new_state] == 0):
                        right_wall = True

                    # vzpočítání nové odměny pro tento stav podle rovnice
                    # pokud-li je zeď na jedné straně kam může robot jít, tak tam není šance, že půjde
                    if left_wall and right_wall:
                        value.append( PROBS[0]*utils[new_state])
                    elif right_wall:
                        value.append( PROBS[0]*utils[new_state] + PROBS[1]*utils[left_new_state])
                    elif left_wall:
                        value.append( PROBS[0]*utils[new_state] + PROBS[2]*utils[right_new_state])
                    else:
                        value.append( PROBS[0]*utils[new_state] + PROBS[1]*utils[left_new_state] + PROBS[2]*utils[right_new_state])
                    
                # výpočet nové hodnoty 
                temp_utils[(state.x, state.y)] = state.reward + DISCOUNT_FACTOR*max(value)

                # Uložení proměné do delta pro 
                if abs(temp_utils[(state.x, state.y)] - temp) > delta:
                    delta = abs(temp_utils[(state.x, state.y)]- temp)
                
                # pokud-li je delta dosnatečně menší než EPSILON, tak se 
                # algoritmus nebude znovu vyhodnocovat
                if delta < EPSILON:
                    ending = True

            elif policy[(state.x,state.y)] == None or policy[(state.x,state.y)] == None:
                temp_utils[state.x,state.y] = state.reward + DISCOUNT_FACTOR*utils[state.x,state.y]

            # překopírování temp_utils do utils
            for state in problem.get_all_states():
                utils[state.x,state.y] = temp_utils[state.x,state.y]

        # time kill kvůli vzpršení času 
        if (time.process_time() - t) > 28 and ending:
            break

    policy = choice_best_policy(utils,problem)
    
    return policy

def policy_evaluetion(problem,DISCOUNT_FACTOR,policy, utils,actions,temp_values):

    """
    Podle dané policy vypočítá hodnoty pro daná polička
    Vrátí slovníky s hodnotami pro další výpočet
    """
    converge = False
    maximum_error = 0.1
    maxstate = (problem.observation_space.spaces[0].n -1 ,problem.observation_space.spaces[1].n -1)
    t1 = time.process_time()

    while converge == False:
        #print(converge)
        converge = False
        
        max_delta = 0
        for state in problem.get_all_states():
            delta = 0 

            #uložení předešlé hodnoty stávajícího stavu
            temp_ss_value = utils[state.x,state.y]

            # resetovani stavu pro nove prohledavani 
            new_state = []
            left_new_state = []
            right_new_state = []
            left_wall = False
            right_wall = False
            #print(problem.get_next_states_and_probs(([state.x],[state.y]),actions[1]))
            #print(state.x,state.y,policy[state.x,state.y])
            if policy[state.x,state.y] != None:
                utils[(state.x,state.y)]
                # rozhodnuti jaky stav se bude prohledavat 
                if policy[state.x,state.y] == actions[2]: # pohyb: "\/"
                    new_state = (state.x,state.y +1)
                    left_new_state = (state.x +1,state.y )
                    right_new_state = (state.x -1,state.y )
                    #print("down")
                elif policy[state.x,state.y] == actions[1]: # pohyb: ">"
                    new_state = (state.x +1,state.y )
                    left_new_state = (state.x,state.y -1)
                    right_new_state = (state.x,state.y +1)
                    #print("left")
                elif policy[state.x,state.y] == actions[3]: # pohyb: '<'
                    new_state = (state.x -1,state.y)
                    left_new_state = (state.x,state.y +1) 
                    right_new_state = (state.x,state.y -1)
                    #print("right")
                elif policy[state.x,state.y] == actions[0]:   # pohyb: "/\"
                    new_state = (state.x,state.y -1 )
                    left_new_state = (state.x -1,state.y )
                    right_new_state = (state.x +1,state.y )
                    #print("up")

                # Ošetření záporných hodnot a hodnot větších než je veliskost prostoru pro hlavní směr
                # když je tam zeď tak robot nikam nepůjde a zůstane v daném poli
                if (new_state[0] < 0 or new_state[1] < 0 or maxstate[1] < new_state[1] or maxstate[0] < new_state[0]):
                    continue 

                # Ošetření záporných hodnot a hodnot větších než je veliskost prostoru pro vedlejší směr levo
                if (left_new_state[0] < 0 or left_new_state[1] < 0 or maxstate[1] < left_new_state[1] or 
                    maxstate[0] < left_new_state[0] or utils[left_new_state] == 0):
                    left_wall = True

                # Ošetření záporných hodnot a hodnot větších než je veliskost prostoru pro vedlejší směr pravo
                if (right_new_state[0] < 0 or right_new_state[1] < 0 or maxstate[1] < right_new_state[1] or
                    maxstate[0] < right_new_state[0] or utils[right_new_state] == 0):
                    right_wall = True

                # Výpočet hodnoty podle nastavené policy 
                if policy[state.x,state.y] == None:
                    pass
                elif right_wall and left_wall: 
                    temp = PROBS[0]*utils[new_state[0:2]]
                    utils[state.x,state.y] = state.reward+ DISCOUNT_FACTOR*temp
                elif right_wall:
                    temp = PROBS[0]*utils[new_state[0:2]] + PROBS[1] * utils[left_new_state[0:2]]
                    utils[state.x,state.y] = state.reward + DISCOUNT_FACTOR*temp
                elif left_wall:
                    temp = PROBS[0]*utils[new_state[0:2]] + PROBS[1]*utils[right_new_state[0:2]]
                    utils[state.x,state.y] = state.reward + DISCOUNT_FACTOR*temp
                else:           
                    temp = PROBS[0]*utils[new_state[0:2]] + PROBS[1]*utils[left_new_state[0:2]] + PROBS[2]*utils[right_new_state[0:2]]
                    utils[state.x,state.y] = state.reward + DISCOUNT_FACTOR*temp


                delta = abs(utils[state.x,state.y] - temp_ss_value)
                if delta > max_delta:
                    max_delta = delta

            else:
                utils[state.x,state.y] = state.reward + DISCOUNT_FACTOR*utils[state.x,state.y]
        
        ## time kill kvůli vypršení času 
        if (time.process_time() - t1) > 1:
            break

        #print(max_delta)
        #print("s")
        if maximum_error > max_delta:
            converge = True

    return utils,temp_values

def policy_improvement(problem,utils,policy,actions):

    """
    Vrátí vylepšenou policy podle vzpočítaných hodnot daných stavů
    """

    # najdeme maximální rozměry pole
    maxstate = (problem.observation_space.spaces[0].n -1 ,problem.observation_space.spaces[1].n -1)
    change = False
    temp_value = []

    # procházeni vsech dosazitelných stavů
    for state in problem.get_all_states():

        temp_policy = policy[state.x,state.y]
        
        # pokud-li stav není termálním stavem, tak vyhodnocujeme
        if policy[state.x,state.y] != None:
            
            # reset
            temp_value = []
            move = []
            
            for act in actions:

                # resetovani stavu pro nove prohledavani 
                new_state = []   

                # rozhodnuti jaky stav se bude prohledavat 
                if act == actions[2]: # pohyb: "\/"
                    new_state = (state.x,state.y +1)
                    
                elif act == actions[1]: # pohyb: ">"
                    new_state = (state.x +1,state.y )
                    
                elif act == actions[3]: # pohyb: '<'
                    new_state = (state.x -1,state.y)

                elif act == actions[0]:   # pohyb: "/\"
                    new_state = (state.x,state.y -1 )

                # Ošetření záporných hodnot a hodnot větších než je veliskost 
                # prostoru pro hlavní směr když je tam zeď tak robot nikam 
                # nepůjde a zůstane v daném poli
                if (new_state[0] < 0 or new_state[1] < 0 or 
                    maxstate[1] < new_state[1] or maxstate[0] < new_state[0]):
                    continue 

                # nebudeme brát v úvahu políčka s 0 hodnotou (stěnou)
                if utils[new_state] == 0.0:
                    continue

                temp_value.append(utils[new_state])
                move.append(act)

            # najdeme nejlepší policy
            if len(temp_value) == 0:
                best_policy = temp_policy
            else:
                i = temp_value.index(max(temp_value))
                best_policy = move[i]

            # pokud-li se nejlepší policy nerovná předešlé policy,
            # tak ji nahradíme
            if temp_policy != best_policy:
                policy[state.x,state.y] = best_policy
                change = True

    return policy,change

def init_utils_policy(problem):
    '''
    Initialize all state utilities to zero except the goal states
    :param problem: problem - object, for us it will be kuimaze.Maze object
    :return: dictionary of utilities, indexed by state coordinates
    '''
    utils = dict()

    
    x_dims = problem.observation_space.spaces[0].n
    y_dims = problem.observation_space.spaces[1].n

    for x in range(x_dims):
        for y in range(y_dims):
            utils[(x,y)] = 0
    
    for state in problem.get_all_states():
        utils[(state.x, state.y)] = state.reward # problem.get_state_reward(state)
    
    return utils

def find_policy_via_policy_iteration(problem,DISCOUNT_FACTOR):

    """
    vratí nejlepší policy metodou policy iteration
    """
    end = False # pomocná ukončovací proměná algoritmu
    change = False # pomocná proměná na signalzaci, že se hodnota změnila

    # nastavení náhodné policy a zjíštění všech možných akcí v každém kroku
    policy,actions = init_policy(problem) 

    # nastavení počátečních hodnot pro každý stav
    values = init_utils_policy(problem)

    # pomocná proměná pro nastavení poč. podmínek 
    temp_values = init_utils_policy(problem)
    t = time.process_time()

    


    # průběh algoritmu
    while end == False:
        end = True

        values,temp_values = policy_evaluetion(problem,DISCOUNT_FACTOR,policy,values,actions,temp_values)
        
        policy,change = policy_improvement(problem,values,policy,actions)

        # pokud-li se změní hodnota algoritmus pokračuje dál 
        if change:
            end = False

        ## time kill kvůli vypršení času 
        if (time.process_time() - t) > 28:
            break
        #print("a")
    return policy


"""
if __name__ == "__main__":
    # Initialize the maze environment
    env = kuimaze.MDPMaze(map_image=MAP, probs=PROBS, grad=GRAD)
    # env = kuimaze.MDPMaze(map_image=GRID_WORLD3, probs=PROBS, grad=GRAD, node_rewards=None)
    # env = kuimaze.MDPMaze(map_image=MAP, probs=PROBS, grad=GRAD, node_rewards=None)
    env.reset()


    #print('====================')
    #print('works only in terminal! NOT in IDE!')
    #print('press n - next')
    #print('press s - skip to end')
    #print('====================')
    

    #print(env.get_all_states())

    #policy1 = find_policy_via_value_iteration(env)
    policy = find_policy_via_value_iteration(env,DISCOUNT_FACTOR,EPSILON)
    env.visualise(get_visualisation_values(policy))
    env.render()
    time.sleep(3)
"""


    


"""
    policy = find_policy_via_policy_iteration(env,DISCOUNT_FACTOR)
    #print(policy)
    env.visualise(get_visualisation_values(policy))
    env.render()
    time.sleep(3)
    """
"""
    #wait_n_or_s()
    #print('Policy:', policy)
    #print('Policy:', policy)
    #utils = init_utils(env)
    #env.visualise(get_visualisation_values(utils))
    env.render()
    if SAVE_EPS:
        env.save_eps()          # save rendered image to eps
    #time.sleep(2) 
"""