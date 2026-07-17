
import kuimaze
import math

class Agent(kuimaze.BaseAgent):

    """
    A-star algorithm 
    Vyhledá nejkratší cestu a tu navrátí od začátku k cíly 
    ve formě [(x1,y1),(x2,y2),..] pokud-li existuje jinak vrátí None
    """

    def __init__(self, environment):
        self.environment = environment

    def find_path(self):
        
        observation = self.environment.reset() # reset environment
        goal = observation[1][0:2] # cílová pozici, kam se chceme dostat
        position = observation[0][0:2] # startovní pozice

        # list uzlů, které byly navštíveny, ale jejich sousedé ještě nebyly 
        # prozkoumány všichni, začínáme samozřejmě od počátečního uzlu
        open_list = set([position]) 

        # list uzlů, které jsme navštívili již
        closed_list = set([]) 
        
        # slovník obsahující všechny na sebe navazující sousedy pro všechny
        # uzly
        parents = dict()
        parents[position] = position
    
        # obsahuje hodnotu stávající vydálenosti od startovní pozice k 
        # ostatním koncům  
        g = dict()
        g[position] = 0

        # algoritmus probíhá dokud je ještě něco neprozkoumáno
        while len(open_list) != 0:

            node = None # reset 
            node = self._get_node_with_lowest_value(node,open_list,g,goal)
            
            # neexistuje cesta
            if node == None:
                return None
        
            # našel se cíl
            if node == goal:
                reconst_path = self.make_path(node,parents,position)
                return reconst_path

            # prohledání všech sousedů ze stávajícího uzlu
            for [m,cost] in self.environment.expand(node):

                #  pokud-li je to nový uzel, který není v otevřeném ani 
                # v uzavřeném listu, tak ho tam přidáme do otevřeného listu 
                # a stávající uzel si zapamatujeme jako, že je ho soused, 
                # také zapíšeme cenu nového uzlu
                if m not in open_list and m not in closed_list:
                    open_list.add(m)
                    parents[m] = node
                    g[m] = g[node] + cost 

                # jinak kontrola jestli je rychlejší m než n a aktualizuje data
                # sousedů s g a pokud-li byl m v uzavřeném listu, tak ho přidá 
                # do otevřeného listu
                else:
                    if g[m] > g[node] + cost: 
                        g[m] = g[node] + cost
                        parents[m] = node
                        if m in closed_list :
                            closed_list.remove(m)
                            open_list.add(m)

            # odstranění node z otevřeného listu a přidání jeho do uzavřeného
            # listu pokud-li ho budeme potřebovat, tak uděláme reverzní akci
            # výše  
            open_list.remove(node)
            closed_list.add(node)
        
        # end while

        return None #reconst_path


    def _get_node_with_lowest_value(self,node ,open_list,g,goal):

        """
        Vyhledání uzlu s nejmenší hodnotou možné cesty a ten vrátí
        """

        for i in open_list:

            if (node == None or g[i] + math.sqrt(math.pow(i[0] - goal[0],2) + math.pow(i[1] - goal[1],2)) 
                < g[node] + math.sqrt(math.pow(node[0] - goal[0],2) + math.pow(node[1] - goal[1],2))):
                node = i        
                
        return node

    def make_path(self,node,parents,position):

        """
        Najde nejmenší cestu od začetku ke konci a tu vrátí
        """

        # pomocné proměné pro uložení celkové cesty
        path = [] 
        reverz_path = []
        
        # vyhledá cestu od konce k začátku 
        while parents[node] != position:
            path.append(node)
            node = parents[node]
    
        path.append(position)

        # otočení cesty, aby byla v pořadí od začátku do konce
        for i in range(len(path)-1,-1,-1):
            reverz_path.append(path[i])

        return reverz_path
