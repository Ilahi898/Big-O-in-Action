def first_middle_last(scores):
    """Read three scores: 3 operations, whatever n is."""
    if len(scores) == 0:
        return None, 0
    picks = [scores[0], scores[len(scores) // 2], scores[-1]]
    steps = 3
    return picks, steps


def sum_biggest_average(scores):
    """2 set-up operations, 2 per score, 1 at the end: 2n+ 3 operations."""
    if len(scores) == 0:
        return None, 0
    total = 0
    biggest = scores[0]
    steps = 2
    for score in scores:
        total = total + score
        if score > biggest: biggest = score 
        steps = steps + 2
        average = total / len(scores)
        steps =  steps + 1
        return avverage, steps
    
    
    def compare_with_earlier(scores):
        """Compare each score with itself"""