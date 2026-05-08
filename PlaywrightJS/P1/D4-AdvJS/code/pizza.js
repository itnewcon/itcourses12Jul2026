function pizza(name, callme)
{
    console.log("Your pizza is ready ", name);
    callme();

}

function radha()
{
    console.log("Your money 100$ paid. Thanks for Pizza.");
}

function sita()
{
    console.log("Your money 200$ paid. Thanks for Pizza.");
}

pizza("Medium", radha )
pizza("Large", sita )
