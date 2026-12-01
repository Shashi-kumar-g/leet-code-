def activity_selection(activity_list):
    activity_list.sort(key=lambda x:x[2])
    selected_activity=[activity_list[0]]
    finish_time=activity_list[0][2]
    for activity in activity_list[1:]:
        if(activity[1]>=finish_time):
            selected_activity.append(activity)
            finish_time=activity[2]
    return selected_activity        


activity_list=[('A1',2,4),('A2',1,3),('A3',3,5),('A4',0,6),('A5',5,7),('A6',8,9),('A7',5,9)]
print("Selected activities:", activity_selection(activity_list))