const hello = function(name)
{
    return "Hello, how are you ? "+name;
}
//console.log( hello("Radha") );



function display(callme)  // callme has hello function
{
    console.log( callme("Radha") );   // callme holds hello function
}

display(hello);   // i am passing variable hello, hello is a function


