<template>
  <v-container class="py-8" fluid>
    <v-row justify="center">
      <v-col cols="12" md="8" lg="7">
        <v-btn
          variant="text"
          color="primary"
          class="mb-4"
          @click="$router.push('/assignments')"
        >
          ← Назад к заданиям
        </v-btn>

        <v-card elevation="8" class="pa-4 mb-5">
          <v-card-title class="text-h5">{{ assignment.title }}</v-card-title>
          <v-card-text class="text-body-1">
            {{ assignment.description }}
          </v-card-text>

          <v-divider class="my-3" />

          <div class="text-subtitle-1 mb-2">Критерии оценки</div>
          <v-chip-group column>
            <v-chip
              v-for="c in criteria"
              :key="c.id"
              variant="flat"
              color="primary"
              class="mb-2"
            >
              {{ c.description }} — {{ c.max_score }} баллов
            </v-chip>
          </v-chip-group>
        </v-card>

        <v-card elevation="8" class="pa-4 mb-5">
          <v-card-title class="text-h6">Отправить решение</v-card-title>
          <v-card-text>
            <v-text-field
              v-model="submissionContent"
              label="Ссылка или текст решения"
              prepend-inner-icon="mdi-link"
              variant="outlined"
            />
          </v-card-text>
          <v-card-actions>
            <v-spacer />
            <v-btn color="primary" @click="submitSolution">Отправить</v-btn>
          </v-card-actions>
        </v-card>

        <v-card elevation="8" class="pa-4">
          <v-card-title class="text-h6">Решения студентов</v-card-title>

          <v-alert
            v-if="submissions.length === 0"
            type="info"
            variant="tonal"
            class="mt-2"
          >
            Решений пока нет.
          </v-alert>

          <v-card
            v-for="s in submissions"
            :key="s.id"
            class="mb-3 mt-3"
            variant="outlined"
          >
            <v-card-text>
              <div class="text-body-1">{{ s.content }}</div>
              <div class="text-caption text-medium-emphasis mt-1">
                ID отправки: {{ s.id }}
              </div>
            </v-card-text>

            <v-divider />

            <v-card-text>
              <div class="text-subtitle-2 mb-2">Оценить решение</div>
              <v-text-field
                v-model="reviewScore"
                type="number"
                label="Баллы"
                variant="outlined"
                density="comfortable"
                class="mb-2"
              />
              <v-text-field
                v-model="reviewComment"
                label="Комментарий"
                variant="outlined"
                density="comfortable"
                class="mb-3"
              />
              <v-btn color="primary" @click="createReview(s.id)">
                Оценить
              </v-btn>
            </v-card-text>
          </v-card>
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

      assignment: {},
      criteria: [],
      submissions: [],

      submissionContent: "",

      reviewScore: "",
      reviewComment: ""

    }
  },

  async mounted() {

    if (!localStorage.getItem('token')) {
      this.$router.push('/login')
      return
    }

    const id = this.$route.params.id

    const assignmentResponse =
      await api.get(`api/assignments/${id}/`)

    const criteriaResponse =
      await api.get("api/criteria/")

    const submissionResponse =
      await api.get("api/submissions/")

    this.assignment = assignmentResponse.data
    this.criteria = criteriaResponse.data
    this.submissions = submissionResponse.data
  },

  methods: {

    async submitSolution() {

      const id = this.$route.params.id
      const userId = localStorage.getItem('userId')

      try {
        await api.post(
          "api/submissions/",
          {
            assignment: id,
            student: userId,
            content: this.submissionContent
          }
        )

        const submissionResponse =
          await api.get("api/submissions/")
        this.submissions = submissionResponse.data

        alert("Решение отправлено")
      } catch (error) {
        const msg = error.response?.data?.detail || "Не удалось отправить решение"
        alert(msg)
      }
    },

    async createReview(submissionId) {

      const userId = localStorage.getItem('userId')

      try {
        await api.post(
          "api/reviews/",
          {
            submission: submissionId,
            reviewer: userId,
            score: this.reviewScore,
            comment: this.reviewComment
          }
        )

        alert("Оценка отправлена")
      } catch (error) {
        const msg = error.response?.data?.detail || "Не удалось отправить оценку"
        alert(msg)
      }
    }

  }

}
</script>
