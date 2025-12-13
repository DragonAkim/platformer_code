import time
from sys import *

set_int_max_str_digits(0)

timer = 0
events = []

class edit():

    def time_event(seconds_to_wait = int(), name_of_time_event = str(), edited_Time = int()):
        global events
        print(seconds_to_wait)
        if seconds_to_wait != 0:
            events.append([name_of_time_event, time.time() + seconds_to_wait, time.time()])
            return([name_of_time_event, time.time() + seconds_to_wait])
        else:
            events.append([name_of_time_event, edited_Time, time.time()])
            return([name_of_time_event, edited_Time])
    
    def delete_event(name_of_time_event = str()):
        global events
        index = None
        for i in range(len(events)):
            if events[i][0] == name_of_time_event:
                index = i
                break
        events.pop(index)

    def download(list_events = list()):
        global events
        events = list_events
    
    def clear():
        global events
        events.clear()

    def editname(oldname = str(), newname = str()):
        global events
        for i in range(len(events)):
            if events[i][0] == oldname:
                index = i
                break
        events[index][0] = newname
        return([newname, events[index][1]])
    
    def edittime(name = str(), newtime = int()):
        global events
        for i in range(len(events)):
            if events[i][0] == name:
                index = i
                break
        events[index][1] = newtime
        return([events[index][0], events[index][1]])
    

    def settimer():
        global timer
        timer = time.time()
        return(timer)
    

    def resettimer():
        global timer
        timer = time.time()
        return(timer)
        
class event():

    def check_time(name_of_time_event = str(), condition = ['<', '>', '=', '<=', '>=', '!='], Round=bool()):
        for i in range(len(events)):
            if events[i][0] == name_of_time_event:
                index = i
                break
        Time = 0
        Time2 = 0
        if Round: 
            Time = round(time.time())
        else: 
            Time = time.time()

        if Round: 
            Time2 = round(events[index][1])
        else: 
            Time2 = events[index][1]

        if Time > Time2 and condition == '>':
            return True
        elif Time < Time2 and condition == '<':
            return True
        elif Time == Time2 and condition == '=':
            return True
        elif Time <= Time2 and condition == '<=':
            return True
        elif Time >= Time2 and condition == '>=':
            return True
        elif Time != Time2 and condition == '!=':
            return True
        else: 
            return False
        
    def divisible(seconds=int(), Round=bool()):
        if Round: Time = round(time.time())
        else: Time = time.time()
        if Time % seconds == 0:
            return([True, Time / seconds])
        else:
            return([False, None])



class get():
    def List():
        return(events)
    def Len_list():
        return(len(events))
    def original_time(name = str()):
        for i in range(len(events)):
            if events[i][0] == name:
                index = i
                break

        return(events[index][2])
    def distance(name = str()):
        for i in range(len(events)):
            if events[i][0] == name:
                index = i
                break

    def timer():
        return(time.time() - timer)
        