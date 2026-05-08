
function display()
{
    var x = 10;
    if(true)
    {
        let y = 20;
        // Use y inside if block, outside this block can not be used
    }
    console.log(y);  // WRONG
    console.log(x);  // OKAY
}

console.log(x);  //WRONG