function fetchData() {
  return new Promise( (resolve,reject) => {
    setTimeout(() => {
        let flag = false;
        if(flag)
        {
            resolve("Data fetched!");
        }else{
            reject("Data failed!");
        }
    }, 1000);
  });
}

fetchData().then(data => {
    console.log(data); // Output after 1 sec: Data fetched!
}).catch(error => {
    console.log("Error:",error);
});
