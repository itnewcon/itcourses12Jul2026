        const add = function(a,b)
        {
            return a+b;
        }        

        const sub = function(a,b)
        {
            return a-b;
        }        

        function display(thisisme)
        {
            
            console.log(thisisme(2,3));
           
        }

        display(sub);
        display(add);
