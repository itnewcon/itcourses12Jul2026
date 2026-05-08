const success =function(){ 
    console.log("Order Delivered.");
}

const rejected =function(){ 
    console.log("Order Rejected.");
}

function delivery(callme)
{
    console.log( callme() );
}

const add = function(x,y){
    return x+y;
}

delivery( ()=>add(2,3) )