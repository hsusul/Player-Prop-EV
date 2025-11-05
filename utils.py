def implied_prob(odds): 
    """
    This function calculates the implied probabilities throgh american odds
    given american odds either engative or positive it calculates the sportsbook projected win percentage for a bet
    
    
    """
    if odds > 0:
        return 100 / (odds + 100) # positive american odds
    else:
        return abs(odds) / (abs(odds) + 100) # negative american odds

def expected_value(prob_win, odds, wager=1):

    """
    This function calculates teh EV for a given probability, odds and wager size
    prob_win is you estimated probability of winning calculated through implied odds
    odds is american odds
    wager is how much you want to bet, default is set to 1
    
    
    """
    if odds > 0:
        profit = (odds/100) * wager
    else:
        profit = (100/abs(odds)) * wager
    loss = wager
    return prob_win * profit - (1 - prob_win) * loss
