def solution(storage, usage, change):
    total_usage = 0
    for i in range(len(change)):
        usage = usage * change[i]/100 + usage
        total_usage += usage
        if total_usage > storage:
            return i
    
    return -1

#10% 증가 : 0.1 
#증가량 : 500(지난달) x 0.1(10%증가) = 50
#최종 : 500 + 50(증가량) = 550 
#-> 이걸 코드로 usage = usage * change[i]/100 + usage 수정