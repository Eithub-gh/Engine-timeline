import json


def give_data(data):


    with open(data, "r") as data1:


        r = data1.read().split()

        if len(r) == 0:

            print("returned 2 times None")

            return None, None



        elif len(r) == 1:

            with open(r[0], "r") as data2:

                print("opened json file")
                data2 = json.load(data)

                x = next(iter(data2))

                if x == "Engine_Data":

                    return r[0][x], None

                else:

                    return None, r[0][x]





        else:

            with open(r[0], "r") as data2:

                x = next(iter(data2))


            return r[0][x], r[1]


