const { test, expect, request } = require('@playwright/test');


test.describe('API Testing with JSONPlaceholder', () => {
    test('Get https://jsonplaceholder.typicode.com/posts - list of posts' ,
        async ({request}) =>{
            const response = await request.get('https://jsonplaceholder.typicode.com/posts');
     
            expect(response.status()).toBe(200);
            const posts = await response.json();
            expect (Array.isArray(posts)).toBeTruthy();
            expect(posts.length).toBeGreaterThan(0);

        });

test('POST https://jsonplaceholder.typicode.com/posts - create a post', 
    async ({ request }) => {
    const newPost = {
      title: 'Playwright API Test',
      body: 'Testing API with Playwright',
      userId: 1
    };


    const response = await request.post('https://jsonplaceholder.typicode.com/posts', {
      data: newPost
    });

     expect(response.status()).toBe(201); // Created
    const resBody = await response.json();
    expect(resBody.title).toBe(newPost.title);
    expect(resBody.body).toBe(newPost.body);

    });



test('PUT https://jsonplaceholder.typicode.com/posts/1 - update post', 
    async ({ request }) => {
        const updatedPost = {
            id: 1,
            title: 'Updated Title',
            body: 'Updated Body',
            userId: 1
        };


    const response = await request.put('https://jsonplaceholder.typicode.com/posts/1', 
        {
            data: updatedPost
        });


    expect(response.status()).toBe(200);


    const body = await response.json();
    expect(body.title).toBe('Updated Title');
  });


  test('DELETE https://jsonplaceholder.typicode.com/posts/1 - delete post', 
    async ({ request }) => {
    const response = await request.delete('https://jsonplaceholder.typicode.com/posts/1');
    expect(response.status()).toBe(200);
  });









}
);

