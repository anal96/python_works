class Calculator:
    def eval(self,*args,**kwrgs):
        if kwrgs.get("operand")=="+":
            print(sum(args))
        elif kwrgs.get("operand")=="*":
            result=1
            for num in args:
                result*=num
            print(result)
        elif kwrgs.get("operand")=="min":
            print(min(args))

        elif kwrgs.get("operand")=="max":
            print(max(args))

calculator_instance=Calculator()
calculator_instance.eval(10,20,30,40,operand="+")
calculator_instance.eval(10,20,30,40,operand="*")
calculator_instance.eval(10,20,30,40,operand="min")
calculator_instance.eval(10,20,30,40,operand="max")
calculator_instance.eval(10,20,30,40,operand="sort")
