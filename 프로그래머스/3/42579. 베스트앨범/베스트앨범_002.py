def solution(genres, plays):
    maps = {}
    genre_total = {}
    # 반목문이 끝나면 maps에는 장르별 재생 횟수가 배열로 들어있다.
    for i in range(len(genres)):
        # 장르 및 재생 횟수를 꺼낸다.
        genre, play = genres[i], plays[i]
        
        if genre not in maps:
            maps[genre] = [(play, i)]
            genre_total[genre] = play
        else:
            maps[genre].append((play, i))
            genre_total[genre] += play
    

    sorted_genres = sorted(genre_total.items(), key = lambda x: x[1], reverse = True)
    answer = []
    
    for genre, _ in sorted_genres:
        songs = sorted(maps[genre], key = lambda x: (-x[0], x[1]))
        for _, idx in songs[:2]:
            answer.append(idx)
    
    return answer
            
    
        
    