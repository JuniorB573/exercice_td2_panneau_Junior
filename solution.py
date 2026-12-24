def solution(board):
    
    nbre_toit = 0
    
    for i in range(len(board)):
        
        if board[i][0] != 0:
            nbre_toit+=1
            
        for j in range(1, len(board[i])):
            if board[i][j] != 0:
                
                cpt = 0
                for k in range(j):
                    if board[i][j] + j - k < board[i][k]:
                        cpt+=1
                        
                if cpt == 0:
                    nbre_toit+=1
                
    return nbre_toit

