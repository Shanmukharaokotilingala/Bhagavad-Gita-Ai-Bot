\\armstrong number
#include<stdio.h>
int main()
{
    int num,rem,temp,sum=0;
    printf("enter the value of num =");
    scanf("%d",&num);
    temp=num;
    while(num>0)
    {
        rem=num%10;
        sum=sum+rem*rem*rem;
        num=num/10;
    }
    if(sum==temp)
    {
        printf("it is a armstrong  number");
    }
    else
    {
        printf("it is not a armstrong number");
    }
    return 0;
}
