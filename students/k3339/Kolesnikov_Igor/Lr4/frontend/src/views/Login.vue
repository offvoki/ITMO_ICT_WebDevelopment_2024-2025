<template>

<v-container class="fill-height" fluid>

<v-row align="center" justify="center">

<v-col cols="12" sm="8" md="4">

<v-card elevation="8" class="pa-4">

<v-card-title class="text-h5 text-center">
Вход
</v-card-title>

<v-card-text>

<v-text-field
label="Логин"
v-model="username"
prepend-inner-icon="mdi-account"
/>

<v-text-field
label="Пароль"
type="password"
v-model="password"
prepend-inner-icon="mdi-lock"
/>

</v-card-text>

<v-card-actions class="flex-column">

<v-btn
color="primary"
block
class="mb-3"
@click="login"
>
Войти
</v-btn>

<div class="text-center">

Нет аккаунта?

<router-link to="/register">
Зарегистрироваться
</router-link>

</div>

</v-card-actions>

</v-card>

</v-col>

</v-row>

</v-container>

</template>

<script>
import api from "../api"

export default {

data() {
return {
username: "",
password: ""
}
},

methods: {

async login() {

try {

const response = await api.post(
"auth/token/login/",
{
username: this.username,
password: this.password
}
)

localStorage.setItem("token", response.data.auth_token)

// получить id текущего пользователя
const me = await api.get("auth/users/me/")
localStorage.setItem("userId", me.data.id)

this.$router.push("/assignments")

}
catch (error) {

const msg = error.response?.data?.non_field_errors?.[0] || "Неверный логин или пароль"
alert(msg)

}

}

}

}
</script>
