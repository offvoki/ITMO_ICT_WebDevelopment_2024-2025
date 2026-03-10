<template>
  <v-container class="py-8" fluid>
    <v-row justify="center">
      <v-col cols="12" md="8" lg="6">
        <v-card elevation="8" class="pa-4">
          <v-card-title class="text-h5">Список заданий</v-card-title>

          <v-divider class="my-3" />

          <v-list lines="two">
            <v-list-item
              v-for="assignment in assignments"
              :key="assignment.id"
              :title="assignment.title"
              :subtitle="assignment.description"
              @click="$router.push(`/assignments/${assignment.id}`)"
              class="rounded-lg mb-2 assignment-item"
            >
              <template #append>
                <v-btn
                  color="primary"
                  variant="tonal"
                  size="small"
                  @click.stop="$router.push(`/assignments/${assignment.id}`)"
                >
                  Открыть
                </v-btn>
              </template>
            </v-list-item>
          </v-list>

          <v-alert
            v-if="assignments.length === 0"
            type="info"
            variant="tonal"
            class="mt-3"
          >
            Заданий пока нет.
          </v-alert>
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
      assignments: []
    }
  },

  async mounted() {
    if (!localStorage.getItem('token')) {
      this.$router.push('/login')
      return
    }

    const response = await api.get("api/assignments/")
    this.assignments = response.data
  }
}
</script>

<style scoped>
.assignment-item {
  border: 1px solid rgba(0,0,0,0.08);
}
</style>
