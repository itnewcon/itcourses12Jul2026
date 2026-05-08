
        const success = function()
        {
            console.log("Product Delivered");
        }

        const rejected = function()
        {
            console.log("Product Rejected");
        }

        function display(report)
        {
            report();
        }

        display(rejected);