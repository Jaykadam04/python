def filterX(task,elements):
    result = []
    for no in elements:
        ret = task(no)
        if(ret==True):
            result.append(no)

    return result

def mapX(task, elements):
    result = []
    for no in elements:
        res = task(no)
        result.append(res)

    return result

def reduceX(task,elements):
    result = 0
    for no in elements:
        result = task(result,no)

    return result
