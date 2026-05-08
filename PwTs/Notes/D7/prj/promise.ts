    function fetchData() : Promise<string>
    {
        return new Promise(
            (resolve, reject) => {
                let parcelDelivered = false;
                if(parcelDelivered)
                {
                    resolve("Data received from server");
                }else{
                    reject("Error: Failed to fetch Data");
                }
                
            }
        );
    }

    fetchData()
        .then( result => { console.log(result); } )
        .catch( error => { console.log("Error",error); })

/*
resolve() → success
reject() → error
.then() → handles success
*/