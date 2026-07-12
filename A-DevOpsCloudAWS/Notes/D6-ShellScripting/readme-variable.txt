Variables in Shell Script
    A variable stores a value that can change
    > nano abc.sh        [write the following ]   [ctr+o save and ctr+x exit]
        name="DevOps"
        echo $name

    >
    > chmod +x abc.sh
    > ./abc.sh

    Output
        DevOps

    add.sh
        x=10
        y=20
        echo $(x+y)

Conditions - to make decision
    greater.sh
        #!/bin/bash
        num=10
        if [ $num -gt 5 ]
        then
            echo "Number is greater than 5"
        fi

    chmod +x add.sh
    chmod +x greater.sh
    chmod +x smaller.sh
    chmod +x equal.sh

    Run:
        ./add.sh
        ./greater.sh
        ./smaller.sh
        ./equal.sh

    Hint:
        common condition operators
        | Operator | Meaning      |
        | -------- | ------------ |
        | -eq      | equal        |
        | -ne      | not equal    |
        | -gt      | greater than |
        | -lt      | less than    |
