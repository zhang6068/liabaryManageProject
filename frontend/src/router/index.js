import { createRouter,createWebHashHistory } from "vue-router";
import BookManage from "@/views/BookManage.vue";    
import Login from "@/views/Login.vue";
import Category from "@/views/Category.vue";
import MainLayout from "@/layouts/MainLayout.vue";
const routes=[
    {
        path:"/",
        redirect:'/login'
    },
     {
            path:"/login",
            name:"Login",
            component:Login,
            meta:{requiresAuth:false} //不需要登录
    },
    {
        path:"/home",
        name:"Home",
        component:MainLayout,
        meta:{requiresAuth:true},
        children:[
        {
            path:"",
            redirect: "book",
        },
        {
            path:"book",
            name:"BookManage",
            component:BookManage,
            meta:{requiresAuth:true}//需要登录
        },
        {
            path:"category",
            name:"Category",
            component:Category,
            meta:{requiresAuth:true}
        }]
    }
]

const router=createRouter({
    history:createWebHashHistory(),
    routes
})


// 全局路由守卫：拦截未登录访问
router.beforeEach((to,from,next)=>{
    const token=localStorage.getItem("token")

    // 目标页面需要登录，且没有token → 跳登录页
    if(to.meta.requiresAuth && !token){
        next("/login")
    }

    // 已登录还去登录页 → 直接跳首页
    else if(to.path === "/login" && token){
        next("/home/book")
    }
    else{
        next()
    }
})

export default router