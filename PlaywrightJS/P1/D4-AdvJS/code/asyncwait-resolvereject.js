function wait(ms) {
  return new Promise( (resolve, reject) => setTimeout(reject, ms));
}


async function runTask() {
  console.log("Starting task...");


  const myPromise = wait(2000);


  myPromise
    .then(() => console.log("Your order delivered..."))
    .catch(() => console.log("Order cancelled"));


  await myPromise;


  console.log("Task finished after 2 seconds");
}


runTask();