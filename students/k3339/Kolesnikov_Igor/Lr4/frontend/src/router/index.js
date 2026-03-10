import { createRouter, createWebHistory } from "vue-router"

import Login from "../views/Login.vue"
import Register from "../views/Register.vue"
import Assignments from "../views/Assignments.vue"
import AssignmentPage from "../views/AssignmentPage.vue"

const routes = [

{
path: "/",
redirect: "/login"
},

{
path: "/login",
component: Login
},

{
path: "/register",
component: Register
},

{
path: "/assignments",
component: Assignments
},

{
path: "/assignments/:id",
component: AssignmentPage
}

]

const router = createRouter({
history: createWebHistory(),
routes
})

export default router