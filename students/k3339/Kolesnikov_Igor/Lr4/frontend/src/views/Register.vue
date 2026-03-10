<template>
  <v-container class="fill-height" fluid>
    <v-row align="center" justify="center">
      <v-col cols="12" sm="8" md="4">
        <v-card elevation="8" class="pa-4">
          <v-card-title class="text-h5 text-center">Регистрация</v-card-title>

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

            <v-text-field
              label="Повторите пароль"
              type="password"
              v-model="password2"
              prepend-inner-icon="mdi-lock"
            />
          </v-card-text>

          <v-card-actions class="flex-column">
            <v-btn color="primary" block class="mb-3" @click="register">
              Зарегистрироваться
            </v-btn>

            <div class="text-center">
              Уже есть аккаунт?
              <router-link to="/login">Войти</router-link>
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
      password: "",
      password2: ""
    }
  },

  methods: {
    async register() {
      try {
        await api.post(
          "auth/users/",
          {
            username: this.username,
            password: this.password,
            re_password: this.password2
          }
        )

        alert("Пользователь создан")
        this.$router.push('/login')
      } catch (error) {
        const msg =
          error.response?.data?.username?.[0] ||
          error.response?.data?.password?.[0] ||
          error.response?.data?.non_field_errors?.[0] ||
          "Не удалось зарегистрировать"
        alert(msg)
      }
    }
  }
}
</script>
