
let myPromise = new Promise(
                    (resolve, reject) => {
                        let success = false;

                        if( success )
                        {
                            resolve("Order Delivered");
                        }else{
                            reject("Delivery Failed");
                        }
                    }
                );

myPromise.then(response=> console.log(response))
        .catch(error=>console.log(error))                